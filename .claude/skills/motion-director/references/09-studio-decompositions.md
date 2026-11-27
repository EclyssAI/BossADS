# 09 — Studio references, decomposed (grammar only, never content)

Measured with `tools/analyze_video.py` on the public videos embedded in each studio page (analysis copies kept outside the repo; only numbers and our notes are stored — see `docs/motion-director/references/*.json`).

## Motionwisp — "Oyé" (motionwisp.com/work/oye) · 29.7 s · 1080×1920 · 60 fps · −14.1 LUFS
- **Structure**: 6 greetings in < 7 s (category before explanation) → mechanism ("hear it / say it / nail it" with a waveform) → conversation → slow-down for "5 minutes a day" → oversized wordmark + accent. The pace slows before the resolution (P-014).
- **Measured**: 5 hard cuts in 30 s (avg shot 4.9 s) — most changes are *in-frame* (type morphs, colour-field swaps); 28 motion events: 13 ease-out, 9 in-out, 5 ease-in, 1 linear (mechanical share 1.7 %); longest still 0.93 s.
- **Camera**: locked (pan p90 ≈ 0) — the type is the camera.
- **Look**: full-frame colour fields (#f84927 red, #252eeb blue, #47c998 green, #f7c220 yellow, #ede0de paper) — colour-field chaptering (P-031); one red accent kept to the wordmark.
- **Type**: huge single words filling the frame width, blob/smear morphs between words, phonetics as second tier (P-032). Product action shown at feed scale instead of a phone mockup.
- **Reusable**: chaptering by colour per step; the product's core action as the visual subject; slow the edit before the name.
- **Note**: it uses small HUD labels (01/06, language codes) — a studio can use chrome deliberately; we still avoid decorative chrome by default.

## Buck — Headspace (buck.co/work/headspace) · 30 s spot + loops · 1920×1080 / 1080² · 24 fps · −23.5 LUFS (broadcast mix)
- **Structure**: a lemon/sun character travels through transformations (sour → stressed → calm → sun → logo) almost as **one take**: 2 cuts in 30 s; scenes change by shape morphs and scale pushes.
- **Measured**: moving ratio 0.37 with long designed holds (2.5 s) on character beats — stillness is a storytelling choice, not dead air; loops show 13-frame front-loaded moves (attack 0.09–0.17).
- **Look**: flat shapes with soft shading, saturated warm palette (#fd740d, #fec300) against a cool accent (#127bf9); end card on warm paper (#eedadd) with app badges ~4.5 s (broadcast norms, longer than social).
- **Reusable**: one protagonist object carried through (P-041); scale/morph transitions instead of cuts; restraint ("space to breathe") between beats.

## Ordinary Folk — "Introducing Spline" (ordinaryfolk.co/project/introducing-spline) · 30 fps clips
- **Structure**: hands pinch a UI selection box → it scales into a full 3D world (UI-to-world transition: the product's own atom builds the next scene, P-012/P-016) → wide low camera on a character on a rock above a stylised sea → in-editor orbit of the scene inside Spline's UI.
- **Measured**: main clip 3 cuts in 4 s (avg 1.0 s, fast trailer rhythm) with camera travel (pan p90 3.0 px/f); in-editor loop: 10 events split evenly ease-in/ease-out, 5-frame micro-moves — interface demo moves are short and snappy.
- **Look**: soft clay materials, gradient sky, complementary palette (#f3dac7 sand, #cb658d pink, #1a4663 deep teal, #7fdcf0 cyan), glossy highlights, character secondary animation.
- **Process page**: listen → script → look & feel (2D/3D/vector/cut-out/hand-drawn) → storyboards/animatic → animation detail → sound/score/VO considered from the start and composed against the animatic.
- **Reusable**: product UI as the portal into the world; material-first 3D; sound designed with the animatic, not after.

## School of Motion (schoolofmotion.com/blog) — craft rules adopted
- Storyboard checks before animating: one job per panel; separate cause from result (add a panel where the viewer must register a change); consistent screen direction; read the script aloud against panels for timing.
- Animation principles in practice: squash & stretch for weight, overlapping action for fluidity, **timing & spacing** as the professional polish (our curve-per-role tables).
- Text animators: complex-looking type from simple per-word/per-character offsets with ranges — our `stagger` + `riseStyle`.
- "Tiny typography decisions": tracking, optical alignment, hierarchy by scale — see `04-typography.md`.

## Cross-reference principles we enforce (numbers from the measurements above + motion-director/ae-motion corpora)
1. In-frame transitions beat hard cuts for brand films (Buck 2 cuts / 30 s; Oyé 5 / 30 s). Cuts, when used, land on the grid.
2. Mechanical (constant-speed) motion stays under ~2 % in studio work; ours is gated at 15 % and targeted at < 5 %.
3. Front-loaded entrances dominate (attack ratio 0.09–0.33), exits/hand-offs are back-loaded.
4. Holds exist, but are designed (character beats, end cards); social cuts keep holds ≤ 1 s.
5. Social mixes land at −14 LUFS (Oyé −14.1); broadcast spots sit lower (Buck −23.5).
