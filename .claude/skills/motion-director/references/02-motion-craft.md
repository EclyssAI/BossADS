# 02 — Motion craft: keyframes, easing, springs, motion blur

## Think like the After Effects graph editor
- **Value graph** = where; **speed graph** = how it feels. Judge the speed graph: entrances peak early and decay long; exits start slow and end at full speed; camera moves are bells.
- Linear speed = mechanical. The only legal linear motion is background drift (`E.cruise`, 1.1–1.5 px/frame) and typing/counters stepped per frame.
- **Spacing over timing**: same duration, different spacing = different weight.
- AE translation: `E.softLand` ≈ Easy Ease Out with 80–90 % influence; `E.cameraIO` ≈ Easy Ease both 60 %; `E.accelExit` ≈ Easy Ease In 75 %.

## One curve per role (`engine/mdk.js` → `E.*`)
| Role | Curve | Numbers @30 fps | Why |
|---|---|---|---|
| Entrance (decisive) | `softLand` = cubic-bezier(.16,1,.3,1) | 10–18 f; 60–72 % of travel in first 4–5 f | attention lands at once, the tail lets the eye catch it |
| Entrance (premium/calm) | `calmLand` (.33,1,.68,1) | 16–24 f | weight |
| Camera punch / snap | `snapSettle` (.05,.9,.1,1) | 1-frame jump to ~90 % + 7–14 f settle | how pros "cut" a state |
| Exit / hand-off | `accelExit` (.5,0,.75,0), `hardExit` (.7,0,.84,0) | 6–13 f, 30–50 % of entrance | what leaves doesn't deserve time; accelerate INTO the cut |
| Camera move / loop | `cameraIO` (.65,0,.35,1), `dolly` | ≥ 20 f | no abrupt start/stop |
| Anticipation | `anticip` (.36,−.35,.6,1) | pull-back 4–8 f before the hit | the gap is the emphasis |
| Overshoot | `overshoot` (+~5 %) | once per film | a payoff, not a habit |

## Springs (closed form, deterministic)
`MDK.spring(t, {k, c})`, presets `SPRING.ui 320/30` (UI), `base 170/26` (containers, camera), `heavy 120/24` (type, logos), `playful 180/12` (rounded mascots only), `gentle 90/19`. A value with several targets = `springTrack` (sum of one spring per change). Physical objects (cards, phones, blades) use springs; data obeys physics (P-026).

## Timing tables
- Word build: 2–3 f per word, uneven gaps (3,2,2,2,3,4) — never a uniform 0.1 s stagger. Longer gap before the stinger word.
- Readable hold after text settles ≥ 0.4 s; one-line claim 0.5–0.6 s each in a triplet.
- Hold before a hit: 4–8 f of stillness (or music cleared 0.2–0.5 s).
- Whip/smear swap: content swaps at peak velocity (max blur) — P-004.
- Beat grid @30 fps: 90 BPM = 20 f, 100 = 18 f, 120 = 15 f, 150 = 12 f.

## Motion blur
Render with `--sub 6 --shutter 0.5` (180° shutter, 6 subframes averaged, **trailing** like a real camera: subframes sample [t, t + 0.5/fps], so a hard cut stays on its frame instead of becoming a 1-frame dissolve). 4 subframes ghost on fast moves; 8 for whips. One grammar per film: either crisp-step or smeared — don't mix. For CSS blur as a stylistic smear, apply only on frames 0–1 of a fast entrance along the travel vector.

## Transitions that read as studio work
Match-cut on shape/position; product-as-wipe (P-009); camera through a screen (zoom until the screen fills the frame, swap to the next scene at max occlusion); the outgoing scene constructs the incoming (P-012); in/out marks that become crop edges; hard cut on a moving frame with a carried object. Fades only for single objects or a calm brand ending.

## Anti-patterns (auto-fail in review)
Uniform easing; overshoot on every pop; items flying from off-screen to slots; groups sliding as one block; exits = entrances reversed; smooth morph between states instead of 1-frame switch + settle; count-up tween to a round number; logo scaling from zero / fading in; zoom tween applied to text separately from the camera.
