# Reusable scenes & techniques (library)

| Scene / technique | Where it lives | What it does |
|---|---|---|
| `collage.js` → `sticker`, `slap`, `cornerPin` | here | born-in-place stickers with parallax & accelerating exits; torn-paper strip slaps; AE-style corner-pin (CSS matrix3d homography) |
| `city_drive.js` | here | vector "city drive" stand-in — ACCENT/fallback only (real photos first, see references/06) |
| Live → cut → vertical (one protagonist) | `productions/qualification/01-product-reveal/index.html` | 16:9 live frame, timeline strip with the peak, brand blades snip on the hit, in/out marks become the crop edges, container morph 16:9 → 9:16 keeping the picture anchored, product caption style, phone bezel, deck of extra cuts, camera through the screen into the end card |
| Beat-locked flow rail | `productions/qualification/02-beat-sync/index.html` (section A) | play-head that ARRIVES on the beat (hardExit between nodes), node pops, word swaps on even beats |
| Colour-field chapters with torn prints | same file (section B) | step per 2 beats, numeral shrinks in from 1.45× with blur, labels on the half-beat, print slapped on |
| Drop montage | same file (section C) | one vertical cut, a new moment on every beat (hard swap + micro-punch), headline built on the bar, half-time fan |
| 3D film strip → cut → vertical slab | `productions/qualification/03-cinematic-3d/index.html` | frames flowing along a path (conveyor), practical light on the chosen frame, extruded brand blades slicing both edges, spring lift + tilt to 9:16 slab, orbit, logo assembly |
| SFX kit | `sfx/*.wav` (regenerate: `tools/audio_engine.py --sfx-library`) | whoosh, swish, impact, thud, subdrop, riser, click, tick, pop, snip, shimmer, glitch, rewind |
| Curves & springs | `easing/presets.json` | per-role curves with frame ranges |
| Camera rigs | `rigs/camera-rigs.md` | 2D/3D rigs incl. through-screen |
