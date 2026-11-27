# 04 — Kinetic typography

- **Words arrive whole on the rhythm** (speech or beat): 3–5 f gaps, longer gap before the stinger. Not letter-by-letter (except a deliberate glyph-by-glyph emphasis on the LAST word, 1 glyph / 3 f).
- **Entrance**: masked rise (translateY 105 % inside overflow:hidden) + rotation 4° + blur clearing over half the duration — `MDK.riseStyle`. Or born in place oversized: 1-frame 1.12–1.2× then `snapSettle` to 1.0 (the hit word).
- **Survivors never re-centre**: lay out the final line first, reveal words in place.
- **Hierarchy by scale, not weight**: headline 7–11 % of frame height, figures 22–29 %, body never < 3.2 % (≥ 46 px at 1920 h). Brand face at its own weight; tight tracking (−0.03 to −0.045 em) for display.
- **Type performs its meaning** (P-017): "cortes" is cut, "rende" multiplies, "vertical" turns 90°.
- **Collage typography**: set lines on real torn paper strips (`_assets/strip_*.png`), each strip rotated ±1–2.5°, slapped in (1.18 → 1.0 in 0.22 s) one beat before its first word.
- **Captions (product style)**: replicate the product's real caption spec (ClipeiAKI: Inter 900 uppercase, 3 words/line, 10 px black outline, accent word #FFD400). Swap rows with a hard cut, never stack two rows of different sentences.
- **Readability gate**: every word readable at 360 px wide for ≥ 0.4 s after settling; contrast ≥ 4.5:1 against what's behind (put text on paper/solid when the photo is busy; coral on red photos fails).
- **Banned**: kicker labels above headlines, tracked-caps HUD labels, counters like "01 / 04" as decoration, a caret typing a headline, centred title on a gradient as the whole frame, "Not just X. It's Y.", "Unlock", "Meet X", "the future of".
