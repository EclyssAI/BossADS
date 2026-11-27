/* Eclyss Motion Development Kit (MDK) — deterministic motion core.
 * Contract: everything visible is a pure function of time t (seconds). No timers, no CSS transitions,
 * no Math.random, no state carried between frames. The page exposes window.seek(t) and window.ready.
 * Works in any page (DOM, Canvas2D, Three.js). License: MIT (Eclyss). */
(function (root) {
  'use strict';
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, k) => a + (b - a) * k;
  const invLerp = (a, b, v) => (b === a ? 0 : clamp((v - a) / (b - a)));
  const remap = (v, a0, a1, b0, b1, ease = (x) => x) => lerp(b0, b1, ease(invLerp(a0, a1, v)));

  /* ---------- cubic-bezier solver (exact 0/1 at the ends — avoids early-trigger bugs) ---------- */
  function bezier(x1, y1, x2, y2) {
    const A = (a1, a2) => 1 - 3 * a2 + 3 * a1, B = (a1, a2) => 3 * a2 - 6 * a1, C = (a1) => 3 * a1;
    const calc = (t, a1, a2) => ((A(a1, a2) * t + B(a1, a2)) * t + C(a1)) * t;
    const slope = (t, a1, a2) => 3 * A(a1, a2) * t * t + 2 * B(a1, a2) * t + C(a1);
    function tForX(x) {
      let t = x;
      for (let i = 0; i < 8; i++) { const s = slope(t, x1, x2); if (Math.abs(s) < 1e-6) break; t -= (calc(t, x1, x2) - x) / s; }
      if (t < 0 || t > 1 || Math.abs(calc(t, x1, x2) - x) > 1e-5) { // bisection fallback
        let lo = 0, hi = 1; t = x;
        for (let i = 0; i < 40; i++) { const v = calc(t, x1, x2); if (Math.abs(v - x) < 1e-7) break; if (v < x) lo = t; else hi = t; t = (lo + hi) / 2; }
      }
      return t;
    }
    return (x) => (x <= 0 ? 0 : x >= 1 ? 1 : calc(tForX(x), y1, y2));
  }

  /* ---------- easing library: one curve per ROLE, not one global ease ---------- */
  const E = {
    linear: (x) => clamp(x),
    // entrances (front-loaded: 60-72% of travel in the first ~25% of time, long settle)
    softLand: bezier(0.16, 1, 0.3, 1),        // expo-out, snappy/decisive
    calmLand: bezier(0.33, 1, 0.68, 1),       // cubic-out, premium/weighty
    snapSettle: bezier(0.05, 0.9, 0.1, 1),    // near one-frame snap + tail (camera punch-ins)
    // exits / hand-offs (back-loaded: end at full speed, the next shot does the settling)
    accelExit: bezier(0.5, 0, 0.75, 0),       // cubic-in
    hardExit: bezier(0.7, 0, 0.84, 0),        // quint-in, whip into a cut
    // camera / loops
    cameraIO: bezier(0.65, 0, 0.35, 1),       // cubic in-out
    dolly: bezier(0.45, 0.05, 0.25, 1),       // slow start, long glide (crane/dolly)
    // character
    anticip: bezier(0.36, -0.35, 0.6, 1),     // pull back then go (anticipation)
    overshoot: bezier(0.34, 1.36, 0.64, 1),   // small overshoot (+~5%), max once per film
    // drift (the only legal linear motion: background life on held frames)
    cruise: (x) => clamp(x),
    bezier,
  };

  /* ---------- closed-form damped spring (step response 0 -> 1) ---------- */
  // stiffness k, damping c, mass m. Presets: ui 320/30, default 170/26, heavy 120/24, playful 180/12.
  function spring(t, { k = 170, c = 26, m = 1, v0 = 0 } = {}) {
    if (t <= 0) return 0;
    const w0 = Math.sqrt(k / m), z = c / (2 * Math.sqrt(k * m));
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z);
      const A = 1, Bc = (z * w0 * A - v0) / wd;
      return 1 - Math.exp(-z * w0 * t) * (A * Math.cos(wd * t) + Bc * Math.sin(wd * t));
    }
    if (z === 1) return 1 - Math.exp(-w0 * t) * (1 + (w0 - v0) * t);
    const r1 = -w0 * (z - Math.sqrt(z * z - 1)), r2 = -w0 * (z + Math.sqrt(z * z - 1));
    const c2 = (v0 + r1) / (r2 - r1), c1 = -1 - c2; // x(0)=0, x'(0)=v0
    return 1 + c1 * Math.exp(r1 * t) + c2 * Math.exp(r2 * t);
  }
  const SPRING = { ui: { k: 320, c: 30 }, base: { k: 170, c: 26 }, heavy: { k: 120, c: 24 }, playful: { k: 180, c: 12 }, gentle: { k: 90, c: 19 } };
  // value that changes target several times = sum of springs, one per change: [[t, target], ...]
  function springTrack(t, keys, cfg = SPRING.base) {
    let v = keys[0][1];
    for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], cfg);
    return v;
  }

  /* ---------- keyframe tracks ---------- */
  // keys: [[t, value, easeIntoThisKey?], ...] value: number | number[]
  function track(t, keys, defEase = E.cameraIO) {
    if (t <= keys[0][0]) return keys[0][1];
    for (let i = 1; i < keys.length; i++) {
      if (t <= keys[i][0]) {
        const [t0, v0] = keys[i - 1], [t1, v1, ez] = keys[i];
        const k = (ez || defEase)(invLerp(t0, t1, t));
        return Array.isArray(v0) ? v0.map((a, j) => lerp(a, v1[j], k)) : lerp(v0, v1, k);
      }
    }
    return keys[keys.length - 1][1];
  }
  // zoom keys must interpolate in log space (equal perceived speed)
  function logTrack(t, keys, defEase = E.cameraIO) {
    return Math.exp(track(t, keys.map(([a, v, e]) => [a, Math.log(v), e]), defEase));
  }

  /* ---------- deterministic randomness ---------- */
  function mulberry32(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function hash1(i, seed = 1) { let x = Math.sin(i * 127.1 + seed * 311.7) * 43758.5453; return x - Math.floor(x); }
  function noise1(x, seed = 1) { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash1(i, seed), hash1(i + 1, seed), u) * 2 - 1; }
  function fbm(x, seed = 1, oct = 3) { let a = 0, amp = 0.5, fr = 1; for (let o = 0; o < oct; o++) { a += amp * noise1(x * fr, seed + o * 17); amp *= 0.5; fr *= 2; } return a; }

  /* ---------- beat map / central timeline ---------- */
  function beatMap(bpm, offset = 0, fps = 30) {
    const spb = 60 / bpm;
    return {
      bpm, spb, offset, fps,
      t: (beat) => offset + beat * spb,                 // beat index -> seconds
      bar: (b, beat = 0) => offset + (b * 4 + beat) * spb,
      frame: (beat) => Math.round((offset + beat * spb) * fps),
      phase: (t) => ((t - offset) / spb) % 1,            // 0..1 inside current beat
      index: (t) => Math.floor((t - offset) / spb),
      // exponential pulse after each beat (for beat punches); decay in seconds
      pulse: (t, decay = 0.12, every = 1) => { const p = (t - offset) / (spb * every); if (p < 0) return 0; const dt = (p - Math.floor(p)) * spb * every; return Math.exp(-dt / decay); },
    };
  }

  /* ---------- 2D camera rig (one transform on a world container) ---------- */
  // keys: [[t, zoom, x, y, rot?, ease?]] ; handheld: amplitude px ; punches: [{t, amt}] exp-decay zoom kicks
  function camera2D(t, { keys, handheld = 0, seed = 7, punches = [], punchDecay = 0.14 }) {
    const z = logTrack(t, keys.map((k) => [k[0], k[1], k[5]]));
    const xy = track(t, keys.map((k) => [k[0], [k[2], k[3], k[4] || 0], k[5]]));
    let zk = 0;
    for (const p of punches) if (t >= p.t) zk += p.amt * Math.exp(-(t - p.t) / punchDecay);
    const hx = handheld * fbm(t * 0.9, seed), hy = handheld * fbm(t * 0.8, seed + 3), hr = handheld * 0.02 * fbm(t * 0.6, seed + 9);
    return { zoom: z * (1 + zk), x: xy[0] + hx, y: xy[1] + hy, rot: xy[2] + hr };
  }
  const camCSS = (c, w, h) => `translate(${w / 2}px,${h / 2}px) rotate(${c.rot}deg) scale(${c.zoom}) translate(${-c.x}px,${-c.y}px)`;

  /* ---------- text helpers ---------- */
  function splitWords(el) {
    const words = el.textContent.trim().split(/\s+/);
    el.textContent = '';
    return words.map((w, i) => {
      const mask = document.createElement('span'); mask.className = 'mdk-mask';
      mask.style.cssText = 'display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .08em;margin:0 -.04em';
      const s = document.createElement('span'); s.className = 'mdk-w'; s.textContent = w; s.style.display = 'inline-block';
      mask.appendChild(s); el.appendChild(mask); if (i < words.length - 1) el.appendChild(document.createTextNode(' '));
      return s;
    });
  }
  // uneven stagger (pros never use a uniform 0.1s): gaps in frames, emphasis gap before the stinger word
  function stagger(start, n, fps = 30, gapsF = [3, 2, 2, 2, 3, 4]) {
    const out = []; let t = start;
    for (let i = 0; i < n; i++) { out.push(t); t += (gapsF[i % gapsF.length]) / fps; }
    return out;
  }
  // masked rise with blur clearing; returns style string for a word given local time
  function riseStyle(lt, dur = 0.45, dist = 105, ease = E.softLand) {
    const k = ease(clamp(lt / dur));
    const blur = (1 - clamp(lt / (dur * 0.5))) * 6;
    return `transform:translateY(${(1 - k) * dist}%) rotate(${(1 - k) * 4}deg);filter:blur(${blur.toFixed(2)}px);opacity:${clamp(lt / 0.06)}`;
  }

  /* ---------- counters that step like pros (decaying step sizes, un-round ends) ---------- */
  function counter(t, t0, t1, from, to, fps = 30) {
    const f = Math.floor((t - t0) * fps), n = Math.max(1, Math.round((t1 - t0) * fps));
    if (f <= 0) return from; if (f >= n) return to;
    return Math.round(lerp(from, to, E.softLand(f / n)));
  }

  /* ---------- page harness: preview controls (only place a clock exists), render hook ---------- */
  function mount({ duration, fps = 30, render, ready = Promise.resolve() }) {
    root.__mdk = { duration, fps };
    root.seek = async (t) => { await render(t); };
    Promise.resolve(ready).then(() => (document.fonts ? document.fonts.ready : null)).then(() => { render(0); root.ready = true; });
    if (/[?&]preview/.test(location.search)) {
      let playing = false, t = 0, last = 0;
      const hud = document.createElement('div');
      hud.style.cssText = 'position:fixed;left:8px;bottom:8px;font:12px monospace;color:#fff;background:#0009;padding:4px 8px;z-index:99999';
      document.body.appendChild(hud);
      const loop = (now) => { if (playing) { t += (now - last) / 1000; if (t > duration) t = 0; render(t); } last = now; hud.textContent = `${t.toFixed(3)}s  f${Math.round(t * fps)}  [space] play  [←/→] frame  [r] replay`; requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
      addEventListener('keydown', (e) => { if (e.code === 'Space') playing = !playing; if (e.key === 'ArrowRight') { t += 1 / fps; render(t); } if (e.key === 'ArrowLeft') { t = Math.max(0, t - 1 / fps); render(t); } if (e.key === 'r') { t = 0; playing = true; } });
    }
  }

  root.MDK = { clamp, lerp, invLerp, remap, bezier, E, spring, SPRING, springTrack, track, logTrack, mulberry32, noise1, fbm, beatMap, camera2D, camCSS, splitWords, stagger, riseStyle, counter, mount };
})(typeof window !== 'undefined' ? window : globalThis);
