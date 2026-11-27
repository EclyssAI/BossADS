# 05 — Composition, lighting, materials and 3D

## Composition (9:16 first, then 1:1 / 16:9 / 4:5 from the same timeline with a layout function — reframe, never crop)
- One protagonist per frame; a clear focal point on a third or the vertical centre line; the eye path follows the motion axis.
- Use depth: foreground (cutouts, palms, stickers) / midground (protagonist) / background (paper, photo, fog). Parallax factor 0.3–0.45 foreground, 0.08–0.25 background.
- Fill the frame: no "small card on a void" (a 0.3 W object on empty ground for > 1 s). Collage pieces break the frame edge.
- Safe areas: action 90 %, title 80 %; keep the bottom 18 % / right 12 % clear of key info for social UI.
- Colour: brand palette as a system — one hue for "acting" (coral), one for "done" (turquoise), dark ink grounds, light paper end card. Grade every photo into the palette (split-tone shadows violet, highlights peach) so mixed sources read as one film (P-023).

## Lighting (3D, Three.js)
| Light | Recipe |
|---|---|
| Key | warm DirectionalLight `#ffd7c2` 3–3.5, high side (5,9,4), PCF soft shadows 2048², radius 6, bias −0.0004 |
| Fill | HemisphereLight violet `#7865ac` / ground ink, 0.4–0.6 |
| Rim | PointLight turquoise `#a4e5dc` behind subject, 30–40, decay 2 — separates silhouettes from dark grounds |
| Practical | coloured point light AT the subject that must be noticed; pulse it to direct attention; dim the key 30–40 % while it glows (P-039) |
| Atmos | Fog matching background colour (start 8–10, end 30–35 units) = depth for free |
Tone mapping ACES Filmic, exposure ~1.05, `SRGBColorSpace` on all colour textures. Bloom subtle (strength 0.2–0.3, threshold ≥ 0.9) — blown bloom reads as cheap.

## Materials
- Hero product/brand objects: `MeshPhysicalMaterial` roughness 0.28–0.35, clearcoat 1, clearcoat roughness 0.15–0.2 (glossy toy-like, Ordinary Folk/Spline feel).
- Photos as surfaces: `MeshStandardMaterial` with the photo as `map` and `emissiveMap` (emissive 0.2–0.3) so they read like screens/prints in low light.
- Floors: real texture (crumpled paper) with mirrored repeat, rough 0.9 — avoids the CG-void look.
- Extruded logo marks: `ExtrudeGeometry` depth 0.14, bevel 0.03/0.025, 3 segments.

## Headless 3D constraints (measured here)
Three.js on SwiftShader: ~0.43 s/frame at 1080×1920 with shadows + bloom → use `--sub 4`, `--jobs 3`. Blender Cycles CPU: ~18 s/frame (32 spp + denoise) → hero stills or ≤ 3 s inserts only, rendered overnight; EEVEE unavailable without GPU/EGL. Pre-render heavy 3D to image sequences only when it pays off.

## Reading studio 3D (from references)
Soft clay/plastic materials, gradient skies, saturated complementary palette, low wide-angle cameras on characters, UI-to-world transitions (a selection box becomes the world — Ordinary Folk "Introducing Spline"), slow orbits inside the product UI (product demo in its own interface).
