# 08 — QA gates and the 0–100 scoring rubric

## Objective gates (`tools/qa.py final.mp4 timeline.json outdir`) — a FAIL is fixed, never justified
| Gate | Pass condition |
|---|---|
| G1 format | resolution, fps, duration = timeline (±1 frame) |
| G2 integrity | no unplanned black ≥ 0.1 s, no unplanned freeze ≥ 0.6 s (declared `qa.holds` exempt) |
| G3 loudness | −15…−13 LUFS, ≤ −0.9 dBTP, tail > −50 dBFS |
| G4 sync | each `qa.hits`: audio onset within ±1 f; visual event within ±1 f (`cut`/`appear`) or [−2 f, +1 f] (`contact`: objects accelerate into the hit, so motion peaks on the last travel frame) |
| G5 motion | linear ("mechanical") share ≤ 15 % of motion-event frames; no unplanned still > 1 s |
| G6 ending | last frame not black; end still ≤ 1.4 s |
| G7 beat grid | (music-led, `qa.beat_sync`) ≥ 90 % of detected cuts within ±1 f of the half-beat grid; a whip that accelerates into a cut can be detected 1–2 f early — report it, don't hide it |
Plus: determinism (render twice → identical `framemd5`), `sheet.jpg`, `energy.png` (motion energy, cuts, beats) and a 12-frame strip around every hit.

## Independent review (agent `md-qa-reviewer`, never the author)
Inputs: final.mp4 sheets/strips, qa.json, timeline.json, the brief, the reference decompositions (`references/09-studio-decompositions.md` and `docs/motion-director/references/`). The reviewer scores each axis 0–10 with **evidence** (timestamp + what is seen/measured) and the weighted total:

| Axis (weight) | 9–10 looks like | ≤ 4 looks like |
|---|---|---|
| Concept & storytelling (15) | one protagonist idea, every beat motivated, product truth | slides with words |
| Motion quality (20) | curve per role, springs on physical things, no dead frames, purposeful overlap | linear/uniform eases, everything slides 24 px |
| Camera & transitions (10) | motivated moves, match/through-screen cuts, swaps at occlusion | static frame + fades |
| Composition & art direction (15) | depth, real textures/assets, palette system, safe areas | small card on void, generic stock look |
| Typography (10) | type performs, readable, hierarchy by scale | deck titles, low contrast |
| Sound & sync (15) | arc, gaps, 1–3 hits on events, −14 LUFS | loop at one level, hits everywhere |
| Product clarity & CTA (10) | viewer can say what it does in one sentence; true claims; clean lockup | unclear what is sold |
| Technical finish (5) | gates pass, motion blur, no artifacts | glitches, tearing, wrong format |

Calibration anchors: the studio references measured in `09` score ~85–95 on their own terms (they are made by teams over weeks). A professional-ready qualification piece is ≥ 75; 60–74 = competent but not studio level; < 60 = not approvable. Scores are about craft, **not** a prediction of views or virality — never present them as such.

## Review protocol
1. Watch the contact sheet in order; note the 3 worst problems with timestamps before scoring.
2. Look at every hit strip; compare visual vs audio offsets in qa.json.
3. Run the slide test: cover the text — if most frames are "flat colour + card", it's a deck.
4. Score, list fixes ordered by impact, and say plainly what is missing to reach the next band.
