# 11 — Lessons log (from independent reviews; newest first). Read before directing a new film.

## 2026-11-27 · Final independent review (all three): 59.3 / 58.5 / 58.8 — NOT yet qualified (target ≥ 75)
Structural gaps that repeat across films (fix these first on the next film):
1. Card/mockup on a void during the payoff — the payoff must fill the frame or live inside a world.
2. No real product on screen — get real UI captures (or honest recreations of real UI atoms, labelled) before animating; stock photos cannot carry a product film.
3. Identical chapter layouts read as a deck — vary layout per chapter or morph inside the frame.
4. Sound arc: hook within 4–6 dB of the body, drop +4–6 dB over the build, music resolves (no cut tail), ≤ 10 SFX per 10 s.
5. Every film ends with a readable mark build (≥ 6 frames of visible assembly), a verified CTA and the signature.
6. Motion between beats: add secondary motion/overlap so beat-locked films don't "blink and stop".
7. Write risers as `ends_at` in the timeline (the engine already ends them on the event) so reviewers read them right.

## 2026-11-27 · Qualification test 3 (Cinematic 3D) — reviewer 57 → fixes applied
1. **The payoff must take the screen.** A 9:16 "cut" floating at 0.5 × 0.5 of the frame for 3 s is a card on a void. Push THROUGH until the protagonist fills ~90 % (it becomes the Reel), then pull back for the mark.
2. **Constant-speed conveyors read as mechanical** (G5 43 %). Give flow a meaning and a rhythm: film advancing one eased step per beat (projector).
3. **Clear the bed before every hit**: a hi-hat 70 ms before the logo hit was detected as the onset (G4 fail) — a 0.18 s gap fixed it without touching the picture.
4. **Sound arc**: the intro must sit 4–6 dB under the lift, or the arc reads inverted.
5. Keep text out of the bottom 18 % (platform UI); separate the logo from the card it labels.

## 2026-11-27 · Qualification test 2 (Beat Sync) — reviewer ≈61 → fixes applied
1. **Hook words must fill the width** (Oyé): size each word to ~90 % of the frame; a 170 px word on an empty field is a weak hook. Put a hit on frame 0 and keep the intro bed within ~6 dB of the build.
2. **Big scale slams ghost with subframe blur** (1.6× → 1.0 in 3 f stepped visibly over 6 subframes): keep slam ratios ≤ 1.25 or smear deliberately.
3. **Exit whips are detected as early cuts** (−67/−100 ms): keep the whip ≤ 0.22 s so the big visual change lands on the beat (G7).
4. **Four identical chapter layouts = a deck**, even with colour fields; vary the layout or morph inside the frame (open issue, see report).
5. Every film ends with a verified CTA and the signature ("Uma marca Eclyss").

## 2026-11-27 · Qualification test 1 (ClipeiAKI Product Reveal) — reviewer score 59.5 → fixes applied
1. **The musical peak must land on the most active picture.** v2 put the "body" section (kick/clap/arp) over a static centred phone (5.6–8.0 s): the energy plot showed a flat valley under the loudest music. Fix: the product acts at feed scale on the peak (moments of the same live swap on each beat, caption words on the beat, punch-ins).
2. **"Live" has to look live.** A still photo + a fast timecode reads as a road, not a stream. Add in-frame life tied to the product (chat flood at the peak, pulsing REC dot) — no faces, no third-party gameplay.
3. **Decoration without motive is clutter.** Palms/skyline added "vibe" but not meaning; 6 elements fought for the frame in 0–3 s. Keep ≤ 3 elements per beat, each with a job.
4. **A device mockup centred on a dark ground is a deck slide**, even with a nice bezel. Push the camera so the product fills the feed, or make it act.
5. **Endings: build the mark for real.** Blades must travel and make contact on the hit (squash 2 f), not fade in; no hard switch while the old screen is visible — wipe a paper sheet over it, then cut on the hit.
6. **Contrast**: brand coral #ff795f on light paper ≈ 2:1 → use #d6452b (≈ 3.9:1) for text on paper; keep coral for shapes.
7. **Subframe motion blur ghosts changing text** (timecodes/counters show two values). Quantise such text per frame (`Math.floor(t*fps)/fps`).
8. **Thrown/ejected cards must clear fast** (softLand 0.34 s) or they hide the new content and its captions.
9. **Risers must lead INTO a hit**, not start on one; don't stack 3 SFX on one frame; ~10 SFX in 10 s is the upper bound.
10. **Shutter convention**: trailing shutter so hard cuts stay on their frame (centred shutter made a 1-frame dissolve, detected +33 ms late).
