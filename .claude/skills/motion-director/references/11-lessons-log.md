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

## 2026-11-27 · Round 2 (narrated films): review of film A (62.5) and the B sync failure, with fixes
1. **Measure voice against music; don't assume.** The stems are now written at the mix's own scale (`mix_vo.wav` / `mix_music.wav`), and the engine prints `speech-over-music`. Round-2 v1 measured only +2.5 to +6 dB. Target: ≥ +10 dB RMS in speech regions, with `vo.duck_db` 14 and `music.gain_db` −9.
2. **Align SFX by ATTACK, not by argmax.** The "snip" has two blade clicks, and its peak is the second one, 28 ms after the attack. Aligning by peak put the attack 28 ms early, and G4 measured −34 ms. `place_sfx` now aligns on the 50 % crossing of a 2 ms envelope.
3. **A consonant can own the hit.** When the narration's syllable falls 40–90 ms from the hit, its onset beats the SFX. `vo.carve_db` (8 dB, from −90 to +40 ms around each `qa.hits`) opens space in the voice. A plain click under speech needs about −6 dB to read.
4. **Karaoke: quantize to the frame and reserve width.** With subframe motion blur, the block swap blended two blocks ("ghosts"). Scaling inline-block words by 1.12 swallowed the spaces between them. Fix: `t = floor(t·fps)/fps` in `karaoke()`, margin .27em, scale ≤ 1.1.
5. **Captions move by scene, only at block boundaries,** and never over the UI's own text, a toast or the grid tiles. On a grid, the caption goes on a torn-paper strip (collage) instead of floating over the tiles.
6. **The verbs in the script must happen on screen.** "Corta / vertical / legenda" was 2.3 s of wallpaper. Now blades cut the 16:9 frame, the 9:16 slab becomes the screen, and the caption is stamped on it. Don't fake a UI that doesn't exist: the real editor is a form, not a timeline.
7. **One photo must not play every role.** Using the same image in 6 places makes the "moment" a non-event. The moment needs to happen: a burst that flashes on the word "quase", with the chat exploding.
8. **End-card rules (owner): no hard cut into the card.** The grid collapses into the icon point, and the paper world opens from there. The lockup lasts ≤ 1.4 s with a continuous push. The loop seam ends with the sheet fully gone on the last frame, so the last frame equals frame 0.
9. **Live UI recapture** works without touching the SaaS: swap the demo media in the isolated scratch DB, reset the clip status there, and re-run the Playwright script.
10. **The caption belongs to the scene (chapter), not only to the words.** Blocks switch at word times, while scenes switch on the beat grid. Without a rule, a block "spills" 1–2 frames into the wrong scene, over UI or an empty field. Rules: a block never appears before its chapter starts; it clears at the next chapter change unless a word is still being spoken; the layout follows the CURRENT chapter.
11. **When a class is styled, clear it when the content clears.** Leaving `band` set while `innerHTML = ''` left an empty dark band on screen.
12. **The brand name is never masked and never "a caption".** Two tools: `vo.shifts` moves a phrase into a following pause (the brand comes right after the drop), and `vo.sfx_duck_db` sidechains the SFX under speech. On a brand moment, set the real wordmark, not "CLIPEIAKI." in caption caps.
13. **Subframe blur produces "combs" above ~150 px/frame.** `render.mjs --boost t0-t1 --boost-sub 32` samples fast moves with 32 distinct subframes and repeats the base samples elsewhere (constant tmix length). `produce.sh` derives the ranges from the previous QA's fast events. WebGL films are too slow for 32 subs: limit peak speed instead.
14. **Relative dates in real UI change the layout.** "enviado há 2 h" became "enviado 27/11/2026" a day later and wrapped a button (+125 px). Pin the demo timestamps in the scratch DB before every recapture, and check the button box JSON.
15. **Never edit a shell script that a queued job is running.** Bash reads scripts incrementally, and an edit broke a render's audio step. Stage edits in the scratchpad and install them when the queue is idle.
16. **Reviewer variance is ±4–5 points** (B v1 63 vs v2 58.5 with real fixes, by different reviewers). Compare defect lists, not only totals. A fix only counts when the reviewer can no longer measure the defect.
17. **A word right after a tap steals the onset** (B 8.0: "aprova!" 80 ms after the tap → G4 +92 ms, even with the click unducked). Fix editorially, not with level: move the phrase so the word's attack IS the tap (`vo.shifts` accepts negative dt into a preceding pause ≥ |dt|) and mark that hit `"carve": false`. Shift its captions by the same dt and re-render the picture.
18. **"Duck pumping" measured in 20 ms RMS can be the kick.** Before changing the sidechain, check whether the jumps fall on the beat grid (A v4: 10.19/10.79/11.40 = beats 17/18/19 at 100 bpm). The real defect there was the hook bed (−41.7 dB vs −26.9 dB body): fix the arrangement of the first section, not the duck.
19. **A grid is a wall unless it plays the beat.** Under the loudest section, one tile must own each beat (pop + brighten + camera lean toward it) and every tile drifts inside its frame; otherwise frame-difference collapses (A v4: 3.1 vs 12.9).
20. **Run produce.sh with `MD_PYTHON=/home/user/.mdvenv/bin/python`** — the system python has no scipy; the audio step fails after a full picture render otherwise.
21. **Never append a `//` comment to a line you patch in a one-line page script.** Twice a scripted edit put `// note` mid-line and swallowed the rest of the statement (`}); else if …`), so the page never became ready and the render timed out after 120 s. Use `/* */` for inline notes and syntax-check the page script (`new Function(js)`) before any render.
22. **Same night, every frame.** B v3 still used qualification-era stock light trails in the strip, cards, chapters and grid; the reviewer read it as wallpaper. When the film's story is "one live", every image must come from that one source set.
23. **Find what makes a G4 visual peak before retiming anything.** C v3 failed at +80 ms; I moved the wordmark twice and the peak did not move. Per-band frame diffs + a diff image of the exact frames (`select=eq(n\,N)`, not `-ss`, which can land on the same frame twice) showed the cause: the karaoke caption "CORTES." sat ON the wordmark and vanished 3 frames after it landed. Fix: the last caption leaves on the same frame the lockup lands (a hand-off, never an overlap). Rule: a lockup frame owns the screen — no caption, toast or chip on top of it.
24. **Auto-boost follows the previous render's events.** B v4's loop lift strobed (6 copies of the CTA at 15.13) because the boost range came from v3's QA (15.30–16.10) after the lift moved earlier. After retiming a fast move, re-render once more or check that the boost list covers it.
25. **After a failed step, never read the previous run's QA as the new result.** An audio-only re-run crashed (a gain range past the buffer end) and `set -e` stopped it, but I read the old `qa.json` and thought "no change". Grep the log for the new LUFS line before reading QA; the engine now clamps gain ranges to the buffer.
26. **The payoff card must fill the frame.** F01 v1→v3 rose 62.5 → 68 → 69 by fixing voids, the burst and the mix, but every reviewer flagged the brand/CTA card at ~55 % of the width on a paper void and the proof caption at the smallest type size. The payoff is where the camera should be closest, not farthest.
