#!/usr/bin/env node
/* Motion Director renderer: deterministic seek(t) page -> frames -> FFmpeg.
 *
 *   node render.mjs --page <dir>/index.html --out out.mp4 [--w 1080 --h 1920 --fps 30 --dur 10]
 *                   [--sub 6 --shutter 0.5]  subframe motion blur (180° shutter); --sub 1 = none
 *                   [--jobs 3]               parallel chunks (one browser page + encoder each), then concat
 *                   [--scale 0.5]            draft resolution (deviceScaleFactor)
 *                   [--webgl]                SwiftShader flags so headless WebGL is not black
 *                   [--stills 0.5,2,4.2]     only capture these times -> <out>_stills/*.png + sheet.jpg
 *                   [--root <dir>]           serve this folder at / (page path relative to it)
 *                   [--img jpeg|png]         capture format (jpeg q95 default: ~3x faster, invisible after x264)
 *
 * The page must define window.seek(t) (async ok) and set window.ready = true when fonts/assets are loaded.
 * A tiny static server serves the page's folder at / and the skill engine at /_mdk/ and three.js at /_three/.
 * Uses the pre-installed Playwright (require('playwright')); never runs `playwright install`.
 */
import { createRequire } from 'node:module';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const HERE = path.dirname(fileURLToPath(import.meta.url));
const SKILL = path.resolve(HERE, '..');

function args() {
  const a = process.argv.slice(2), o = {};
  for (let i = 0; i < a.length; i++) if (a[i].startsWith('--')) { const k = a[i].slice(2); o[k] = a[i + 1] && !a[i + 1].startsWith('--') ? a[++i] : true; }
  return o;
}
const A = args();
if (!A.page || !A.out) { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('*/')[0]); process.exit(1); }
const W = +(A.w || 1080), H = +(A.h || 1920), FPS = +(A.fps || 30), SHUTTER = +(A.shutter || 0.5);
// --boost "t0-t1,t0-t1" [--boost-sub 32]: fast moves get BSUB distinct subframes; elsewhere the base --sub samples are repeated
// so the averaging window (tmix) keeps a constant length. Removes the discrete "comb" copies on >150 px/frame moves.
const BOOST = String(A.boost || '').split(',').filter(Boolean).map((r) => r.split('-').map(Number));
const BASE_SUB = +(A.sub || 1), BSUB = BOOST.length ? Math.max(BASE_SUB, +(A['boost-sub'] || 32)) : BASE_SUB;
const SUB = BSUB;                                           // samples per output frame fed to tmix
const inBoost = (t) => BOOST.some(([a, b]) => t >= a - 1e-6 && t <= b + 1e-6);
const SCALE = +(A.scale || 1), JOBS = +(A.jobs || 1), IMG = A.img || 'jpeg';
const pageFile = path.resolve(A.page), pageDir = path.dirname(pageFile);
const ROOT = path.resolve(A.root || pageDir); // serve a parent folder (shared brand assets) with --root

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.wav': 'audio/wav', '.glb': 'model/gltf-binary', '.hdr': 'application/octet-stream' };
function threeDir() {
  const cands = [path.join(pageDir, 'node_modules/three'), path.join(SKILL, 'vendor/node_modules/three')];
  return cands.find((d) => fs.existsSync(d)) || cands[1];
}
function serve() {
  const roots = [['/_mdk/', path.join(SKILL, 'engine')], ['/_lib/', path.join(SKILL, 'library')], ['/_three/', threeDir()], ['/', ROOT]];
  const srv = http.createServer((req, res) => {
    const url = decodeURIComponent(req.url.split('?')[0]);
    for (const [pre, dir] of roots) {
      if (!url.startsWith(pre)) continue;
      const f = path.resolve(dir, '.' + url.slice(pre.length - 1));
      if (!f.startsWith(path.resolve(dir))) { res.writeHead(403).end(); return; }
      if (fs.existsSync(f) && fs.statSync(f).isFile()) {
        res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' });
        fs.createReadStream(f).pipe(res); return;
      }
    }
    res.writeHead(404).end();
  });
  return new Promise((r) => srv.listen(0, '127.0.0.1', () => r(srv)));
}

async function openPage(browser, url) {
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: SCALE });
  const page = await ctx.newPage();
  page.on('pageerror', (e) => console.error('[page error]', e.message));
  page.on('console', (m) => { if (m.type() === 'error') console.error('[console]', m.text()); });
  await page.goto(url, { waitUntil: 'load' });
  await page.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
  await page.evaluate(() => { document.getAnimations?.().forEach((a) => a.pause()); const s = document.createElement('style'); s.textContent = '*{transition:none!important;animation-play-state:paused!important;caret-color:transparent!important}'; document.head.appendChild(s); });
  return page;
}
async function grab(page, t) {
  await page.evaluate(async (tt) => { await window.seek(tt); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); }, t);
  return page.screenshot(IMG === 'png' ? { type: 'png' } : { type: 'jpeg', quality: 95 });
}

function encoder(file) {
  const inRate = FPS * SUB;
  const vf = [];
  if (SUB > 1) vf.push(`tmix=frames=${SUB}`, `select='eq(mod(n\\,${SUB})\\,${SUB - 1})'`, `setpts=N/(${FPS}*TB)`);
  vf.push('scale=in_range=pc:out_range=tv:out_color_matrix=bt709', 'format=yuv420p');
  const p = spawn('ffmpeg', ['-nostdin', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(inRate), '-i', '-', '-vf', vf.join(','), '-r', String(FPS),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((r, j) => p.on('close', (c) => (c === 0 ? r() : j(new Error('ffmpeg exit ' + c)))));
  return { write: (buf) => new Promise((r) => (p.stdin.write(buf) ? r() : p.stdin.once('drain', r))), end: async () => { p.stdin.end(); await done; } };
}

async function main() {
  const { chromium } = require('playwright');
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/${path.relative(ROOT, pageFile).split(path.sep).join('/')}`;
  const flags = ['--force-color-profile=srgb', '--disable-lcd-text', '--font-render-hinting=none', '--hide-scrollbars'];
  if (A.webgl) flags.push('--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl');
  const browser = await chromium.launch({ args: flags });
  const t0 = Date.now();
  try {
    if (A.stills) {
      const dir = A.out.replace(/\.mp4$/, '') + '_stills'; fs.mkdirSync(dir, { recursive: true });
      const page = await openPage(browser, url);
      const times = String(A.stills).split(',').map(Number), files = [];
      for (const t of times) {
        const f = path.join(dir, `t${t.toFixed(2).padStart(6, '0')}.png`);
        await page.evaluate(async (tt) => { await window.seek(tt); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); }, t);
        fs.writeFileSync(f, await page.screenshot({ type: 'png' })); files.push(f);
      }
      const cols = Math.min(6, files.length);
      spawnSync('ffmpeg', ['-v', 'error', '-y', ...files.flatMap((f) => ['-i', f]), '-filter_complex', files.map((_, i) => `[${i}]scale=360:-2,drawtext=text='${times[i].toFixed(2)}s':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6[v${i}]`).join(';') + ';' + files.map((_, i) => `[v${i}]`).join('') + `xstack=inputs=${files.length}:layout=${files.map((_, i) => `${(i % cols) ? Array.from({ length: i % cols }, () => 'w0').join('+') : 0}_${Math.floor(i / cols) ? Array.from({ length: Math.floor(i / cols) }, () => 'h0').join('+') : 0}`).join('|')}:fill=black`, path.join(dir, 'sheet.jpg')], { stdio: 'inherit' });
      console.log('stills ->', dir);
      return;
    }
    const DUR = +(A.dur || (await (async () => { const p = await openPage(browser, url); const d = await p.evaluate(() => window.__mdk?.duration); await p.context().close(); return d; })()));
    const N = Math.round(DUR * FPS);
    const chunks = Array.from({ length: JOBS }, (_, j) => [Math.floor((N * j) / JOBS), Math.floor((N * (j + 1)) / JOBS)]);
    const parts = chunks.map((_, j) => A.out.replace(/\.mp4$/, '') + `.part${j}.mp4`);
    let doneFrames = 0;
    await Promise.all(chunks.map(async ([a, b], j) => {
      const page = await openPage(browser, url);
      const enc = encoder(parts[j]);
      for (let f = a; f < b; f++) {
        const k = inBoost(f / FPS) ? SUB : BASE_SUB, rep = SUB / k;   // distinct samples this frame, each written rep times
        for (let s = 0; s < k; s++) {
          // trailing shutter (like a real camera: opens AT the frame time) so hard cuts stay on their frame
          const t = SUB > 1 ? f / FPS + (s / k) * SHUTTER / FPS : f / FPS;
          const img = await grab(page, Math.max(0, t));
          for (let r = 0; r < rep; r++) await enc.write(img);
        }
        if (++doneFrames % 30 === 0) process.stdout.write(`\r${doneFrames}/${N} frames  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
      await enc.end(); await page.context().close();
    }));
    const list = A.out + '.concat.txt';
    fs.writeFileSync(list, parts.map((p) => `file '${path.resolve(p)}'`).join('\n'));
    spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', A.out], { stdio: 'inherit' });
    parts.forEach((p) => fs.rmSync(p, { force: true })); fs.rmSync(list, { force: true });
    console.log(`\n${A.out}: ${N} frames x ${SUB} sub in ${((Date.now() - t0) / 1000).toFixed(1)}s (${((Date.now() - t0) / N).toFixed(0)} ms/frame)`);
  } finally { await browser.close(); srv.close(); }
}
main().catch((e) => { console.error(e); process.exit(1); });
