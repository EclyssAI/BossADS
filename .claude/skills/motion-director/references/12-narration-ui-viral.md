# 12 — Narration, real product UI, viral rules (round 2 learnings)

## Narration (ElevenLabs connector)
1. Write the script first (hook ≤ 7 words; one claim per line; only verified claims; plan-specific numbers only with the plan named).
2. One brand voice for the whole campaign (current: "Marcio — Viral Hook Narrator", PT-BR, `eleven_v4`; audio tags like `[energetic]`, `[calm, cinematic]`).
3. **Spell the brand phonetically in the spoken text** ("Clipei Aqui"); "ClipeiAKI" is read as "Clipei a Kai". Keep the real spelling on screen.
4. Check credits first (`account_get_usage`); generate into one flow; poll; **download the takes immediately** (signed URLs expire).
5. Pick takes by ear-proxy: Whisper transcript must match the script (brand pronounced right), energy fits the film.
6. `tools/vo_align.py` → word timings (local, free) → `captions` in `timeline.json` (script-exact words, Whisper timings).
7. `timeline.json.vo = {file, t, duck_db, mix_db}` → `audio_engine.py` places the VO and ducks the music by sidechain (80 ms attack / 300 ms release).

## Picture follows the voice
- Visual change lands 0–110 ms BEFORE the word (quantise chapter cuts to the quarter-beat at or before the word onset in music-led films).
- Literalise the verbs: "corta" = blades/marks cut on that frame; "vertical" = 16:9 → 9:16 snap; "legenda" = the caption appears; "aprova"/"baixa" = real taps on the real buttons; "rende" = many cuts appear.
- **Karaoke captions of the narration in the product's own caption style** (Inter 900, 10–11 px black outline, active word #FFD400 and ~1.12×, 2–3 words per block, lower third above the 18 % UI zone). Never stack it on another caption: move it when the picture carries its own text.

## Real product UI (truth on screen)
- Run the product locally, read-only: isolated data dir (e.g. `VM_DATA_DIR=<scratch>`), `PYTHONDONTWRITEBYTECODE=1`, dev-only grants, no changes to the repo.
- Seed only the isolated local DB with illustrative content (licensed photos, no streamers) to reach real states: project ready, cuts "Para revisar", "Aprovar corte" → "Baixar MP4" + toast, editor.
- Capture with Playwright at 432×768 @2.5x = native 1080×1920; accept consent/guide like a user; save element boxes (`boundingBox`) to place taps exactly.
- Animate ON the captures: match-cut a story frame into a real card thumbnail, push into a card until it fills the feed, oversized finger that parks then presses (squash 0.8 for 3 f) on the real button, state swap on the press frame.
- Label in the project README: UI real, content illustrative.

## Viral rules (from `/viralizei`, applied to ads)
Cold open on the climax (frame 0 = action), hook in 0–3 s, structure trigger → context → escalation → reaction → payoff, karaoke captions readable muted, zoom alternation/punch-ins on key words, no silence > 1 s, loop seam when possible.

## Endings — never a hard cut (owner rule; gate G8)
The last 0.5 s keeps moving (slow push/orbit, or a sheet sliding to reveal the opening frame = loop seam) and the score resolves on a sustained tonic with a tail (`music.ending = "resolve"`, `resolve_at`, `fade_out`). `qa.py` G8 fails if the tail is frozen or the audio does not decay to ≤ −24 dBFS.

## Editing tool: ArtCraft PhotoCraft (approved)
`photocraft-cli run <img> --cmd image.adjustments.curves --params '{"points":[[0,10],[64,40],[190,215],[255,250]]}' --cmd image.adjustments.vibrance --params '{"vibrance":25}' --out out.jpg` (~0.5 s). 1009 commands (`photocraft-cli commands --filter <text>`), batch folders, PSD round-trip for client-editable collages, MCP server (`photocraft-cli mcp`).
