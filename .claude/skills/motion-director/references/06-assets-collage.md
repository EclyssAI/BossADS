# 06 — Real assets, B-roll, licensing and collage

Self-made vector scenes look generic. Default to REAL material, then design it.

## Priority of sources
1. **The product itself**: real UI captures (Playwright screenshots of the running app/landing), real outputs (exported cuts), real brand files (logo, fonts, palette). Never invent screens.
2. **Client-owned media** with written release (footage, photos, voices).
3. **Open licensed photos** — `tools/assets/commons_fetch.py` (Wikimedia Commons API, high-res, CC0/PD/CC BY only) and `tools/assets/openverse_fetch.py` (Openverse API; anonymous rate limit is tight: few queries, `page_size ≤ 20`). Both write `manifest.json` with author/licence/URL and a `sheet.jpg` — LOOK before using.
4. **Free-licence stock with API keys** (Pexels/Pixabay video B-roll) only when the user provides a key; Unsplash only through its official API with a key (never scrape internal endpoints).
5. **Generated imagery** (ArtCraft Studio, other image/video models) only with explicit approval, never for people or the product UI, labelled as illustration.

## Licence rules
- Allowed: CC0, Public Domain, CC BY (credit author + licence + source + "changes made"). Excluded: CC BY-ND (no derivatives — collage is a derivative), CC BY-SA (share-alike could bind the ad), NC (non-commercial).
- No identifiable people without a model release; no third-party brand marks visible (logos on controllers/phones/keyboards imply endorsement); no real business names on signage; check what a photo documents (e.g. a protest) and crop away text.
- Keep `CREDITS.md` per production and put the credit line in the post caption for CC BY.
- Public repository: commit processed derivatives + credits, never paid/stock files whose licence forbids redistribution (keep those out of git and ship a fetch script).

## Collage toolkit (`tools/assets/collage.py`, deterministic)
| Technique | Command | Use |
|---|---|---|
| Cutout (IS-Net via rembg, MIT) | `cutout in out.png --trim [--sticker 14]` | objects/silhouettes as floating stickers with a white paper margin |
| Torn print | `torn in out.png --edge 22 --border 18` | photos as torn prints; paper strips for type |
| Duotone | `duotone in out --dark #101013 --light #ff795f [--mid]` | unify mixed photos into the palette |
| Split-tone grade | `grade in out --shadows #2a1f45 --highlights #ffb199` | subtle brand grade + grain |
| Halftone | `halftone in out.png --cell 10` | print texture overlays |
| Screen replace | `screen device.jpg content.png out.png --quad …` | corner-pin content into a real device photo (needs a frontal-enough screen) |
| Art-directed crop | `crop in out --aspect 9:16 --focus x,y` | reframe photos around a focal point |
In the browser: corner-pin with CSS `matrix3d` from a homography; parallax via per-layer depth factors inside one camera group; stickers born in place (0 → 1.12 → 1.0) and leaving with `hardExit`; paper texture as background in dark (ink-mapped) and light versions.

## ArtCraft (getartcraft.com) — evaluated, preferred editor when approved
Open-source (MIT/Apache-2.0) suite in Rust: PhotoCraft (layered editor, PSD round-trip, 500+ commands), EffectCraft (motion/VFX), VectorCraft, FilmCraft, SoundCraft, plus ArtCraft Studio (generative). **Built for agents**: every command runs from CLI (`photocraft-cli run file.psd --cmd … --out …`, `batch --actions grade.json`), a JSON control channel, or an MCP server (`photocraft-cli mcp`). Linux tarball/AppImage available (PhotoCraft 0.23.1, ~390 MB). Use it for: PSD-based collage layouts the client can open and edit, adjustment-layer grades, smart-object mockups, batch grading of asset folders. Status: early alpha; verify the release checksum before running; running a downloaded binary needs the user's go-ahead in this environment.
