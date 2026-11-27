# 03 — Camera rigs and cinematic moves

## 2D camera (`MDK.camera2D`)
One transform on a world container: keys `[t, zoom, x, y, rotDeg, ease]`, zoom interpolated in **log space** (equal perceived speed), optional `punches` (exp-decay zoom kicks), `handheld` (fbm noise, px). Rules:
- Never zoom in then out back-to-back. Camera never fully settles on UI (parallax 2–2.4× between layers).
- Beat punches: +0.012 per beat, +0.03–0.04 per bar/hit, decay 0.09–0.16 s.
- Type is never zoomed on its own track — it lives inside the camera group (except end cards in viewport space).

## Move library (`library/rigs/camera-rigs.md` has code)
| Move | Use | Numbers |
|---|---|---|
| Push-out reveal | start tight on a detail (badge, cursor), pull back to context | 2.0× → 1.0× in 1.2–1.5 s, `dolly` |
| Push-in to hit | build tension into a moment | +5–13 % over 1–1.5 s, `cameraIO`, punch on hit |
| Follow (P-006) | camera tracks the point of action | lag 2–4 f, roll −3°→0 on settle |
| Whip / smear | change subject at speed | accelerate (hardExit) 8–12 f, swap at peak, 6–10 f settle |
| Through-screen | enter a device/frame into the next scene | zoom until frame fill (ratio = viewport/screen), swap at max blur |
| Crane (3D) | low → high to reveal geography | dolly ease 1.5–2 s, keep horizon level |
| Top-down (3D) | read a layout/strip/map | fov 32–36, small z offset to define "up" |
| Orbit (3D) | hero a product | 20–35° over 1.5–2.5 s, slight low angle (hero), radius shrinking 10–15 % |
| Rack focus (3D) | shift attention | fog/DOF swap over 10–16 f |
| Handheld breath | life on held shots | 2–3 px (2D) / 0.02–0.03 u (3D), 0.6–0.9 Hz fbm |

## 3D camera (Three.js)
Track position and look-at separately with `MDK.track` per key; roll applied after `lookAt` (`camera.rotateZ`). FOV 32–40 for vertical product work (wider distorts faces/devices). Animate FOV only when it means something (dolly-zoom). Keep one dominant axis of travel per shot (P-021).

## Blocking checklist
Screen direction stays consistent across cuts; the camera follows cause→effect (P-018); every move has a reason (reveal, follow, emphasise, transition); the strongest move lands on the strongest beat.
