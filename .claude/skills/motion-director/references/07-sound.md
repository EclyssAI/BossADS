# 07 — Sound: beat grids, SFX, mixing

## Modes
| Mode | When | Picture timing source |
|---|---|---|
| Music-led kinetic | ≤ 15 s, type/motion is the message | beat grid in frames |
| Voice-led | explainer/story with claims | word timings of the VO (text lands 0–2 f before the word; reveals ≤ 5 f early) |
| Hybrid | one VO line over music | grid for cuts, words for the line |

## Grid
Pick a tempo whose beat is a whole number of frames (30 fps: 90 BPM = 20 f, 100 = 18 f, 120 = 15 f). All cuts and big hits on multiples of the beat (or half-beat for syncopation). `timeline.json.meta.bpm/offset` drive both `MDK.beatMap` (picture) and `audio_engine.py` (music) — never two grids.

## Arc (sound is designed, not wallpaper)
- Sections follow the edit: intro (pad/hats) → build (kick/bass) → **gap** (−15…−20 dB, 0.2–0.3 s) → drop on the key visual → half-time or resolve → tag.
- 1–3 hand-picked hits tied to visible events (the cut, the hit word, the logo). A sound on every cut is a tell.
- Duck music 4–10 dB while the viewer reads; clear it 8–15 dB before the biggest move.
- The score covers the whole cut; resolve on the last grid unit; no digital silence at the end.

## SFX map (library/sfx, synthesized, licence-free)
| Event | SFX | Gain vs mix | Placement |
|---|---|---|---|
| Cut/snip by the brand mark | `snip` + `thud` | −3 / −9 dB | transient peak ON the contact frame |
| Logo / name slam | `impact` or `subdrop` + `shimmer` tail | −5…−9 dB | on the first big frame |
| Whip / smear | `whoosh` (0.3–0.6 s) | −12…−15 dB | peak 3–4 f before peak velocity |
| Quick move | `swish` | −14 dB | at peak velocity |
| Word/caption pops | `tick` (a word, never a letter) | −20 dB | on the word frame, sparse |
| Small state flips | `pop` | −16…−19 dB | on the frame |
| Build into hit | `riser` (ends ON the hit, hard stop) | −14 dB | ends at the hit |
Choose 3–5 SFX kinds per film and reuse them. `audio_engine.py` aligns each SFX's **measured transient peak** (argmax) to the event time; risers end on it.

## Mix targets (enforced by `audio_engine.py` + `qa.py` G3)
−14 LUFS integrated, ≤ −1 dBTP after AAC (engine limits to −2 dBTP in the WAV to absorb codec overshoot), no silent tail (> −50 dBFS over the last 0.4 s), music −5…−7 dB under SFX hits, sidechain pump from kicks on bass/pad (−55 %, 90 ms). Deterministic: no dynamic loudnorm (it pumps on short films).

## Limits (be honest)
The synthesized score is clean, exact and licence-free but simple. For flagship ads, pair the grid with a licensed track (client-provided, or a free-licence library the client approves) or a composer; keep the same timeline (sections, gaps, hits) and measure the drop with `analyze_video.py` / librosa — never trust a library's auto-grid.
