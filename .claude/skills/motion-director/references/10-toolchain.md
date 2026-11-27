# 10 — Toolchain: decision, benchmarks, licences, security

## Decision
**Primary**: MDK seek(t) pages (HTML/CSS/Canvas + Three.js) → Playwright Chromium (pre-installed) → FFmpeg; Python (numpy/scipy/librosa/OpenCV/PySceneDetect) for audio and QA. Chosen after head-to-head tests on the same 3 s scene (1080×1920, 30 fps):

| Stack | Render 3 s | Deterministic | Notes | Verdict |
|---|---|---|---|---|
| MDK + render.mjs | 6.1 s (68 ms/f); 16.2 s with 6-subframe motion blur ×3 jobs | yes (identical framemd5) | no deps beyond pre-installed Playwright/FFmpeg; full control; real motion blur | **primary** |
| HyperFrames 0.9.102 (Apache-2.0) | 9.6 s (+3.9 s setup) | yes | great linter/"craft" check and Studio editing; pulls GSAP from CDN and Google Fonts at check time; PostHog telemetry (opt out: `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`); 124 MB | secondary when the client wants Studio editing |
| Remotion 4.0.547 | 17.3 s incl. bundling | yes | React; **Remotion License: companies > 3 people need a paid Company License** | only with a licence |
| Motion Canvas 3.17 (MIT) | — | — | npm install stalled on vite peer conflict (needs vite 4/5); no first-party headless renderer | rejected |
| Three.js 0.187 (MIT) | 429 ms/frame 1080×1920 w/ shadows+bloom on SwiftShader | yes | used inside MDK pages for 3D | **primary 3D** |
| Blender 4.5.3 LTS (GPL) | Cycles CPU 17.9 s/frame (32 spp + denoise); EEVEE fails (no GPU/libEGL) | yes | 377 MB download (sha256 verified) | on demand: hero stills/short inserts |
| GSAP 3.15 (Standard "no charge" licence) | — | seekable (`tl.seek`) | free incl. commercial; licence forbids use in tools competing with Webflow | optional inside pages, vendored |
| FFmpeg 6.1 (LGPL/GPL build) | — | — | encode, mux, ebur128, black/freeze detect | primary |
| librosa 1.0.1 (ISC) / PySceneDetect 0.7.3 (BSD-3) / OpenCV 5.1 (Apache-2.0) | — | — | beats/onsets, cuts, flow, palette | primary QA |
| rembg 2.0 (MIT) + IS-Net weights | ~45 s first run (downloads 179 MB model) | yes | cutouts | primary assets |
| ArtCraft PhotoCraft 0.23.1 (MIT/Apache-2.0) | ~0.5 s per chained edit (headless CLI) | yes | approved by the user and running: CLI `run`/`batch`, 1009 commands, PSD round-trip, MCP | **primary image editor** |
| ElevenLabs (connector, user's plan) | ~10 s per take | — | PT-BR narration (`eleven_v4`), spends user credits (check `account_get_usage`) | narration |
| faster-whisper 1.2 (MIT) small int8 | ~20 s for 6 takes | yes | local word timings for karaoke captions | VO alignment |

## Security & hygiene
- Downloads (media, repos) live in the scratchpad, are treated as untrusted data, decoded with Pillow/FFmpeg only; Python runs with `-I`.
- Third-party skills/repos were read for ideas, not executed. Model weights fetched only by rembg from its official release.
- Pinned versions: `vendor/package.json` (three 0.187.0; `npm audit`: 0 vulnerabilities). Python deps listed in SKILL.md.
- No secrets, no paid APIs, no publishing. Telemetry off for any CLI that has it.

## Performance tips
`--jobs 3` on 4 cores; `--sub 4` for WebGL, `--sub 6` for DOM; draft at `--scale 0.5 --sub 1`; stills first; re-render only what changed.
