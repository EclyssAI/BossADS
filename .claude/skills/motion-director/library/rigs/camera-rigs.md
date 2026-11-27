# Camera rigs (copy-paste, deterministic)

## 2D: push-out reveal from a detail, follow, punch on hits, whip into a screen
```js
const cam = MDK.camera2D(t, {
  keys: [ // [t, zoom, x, y, rotDeg, easeIntoThisKey]
    [0.0, 2.15, 250, 600, -3],                 // tight on the detail (badge)
    [1.45, 1.07, 540, 830, 0, MDK.E.dolly],    // reveal context
    [2.9, 1.13, 540, 900, 0, MDK.E.cameraIO],  // lean into the moment
    [4.7, 1.00, 540, 990, 0, MDK.E.cameraIO],  // follow the object
    [7.7, 0.965, 540, 1000, 0.6, MDK.E.cruise],// breathe
    [8.4, 1.93, 540, 1010, 0, MDK.E.hardExit], // whip INTO the screen (ratio = viewport / screen)
  ],
  punches: [{ t: 3.0, amt: 0.035 }, { t: 5.4, amt: 0.025 }], punchDecay: 0.16,
  handheld: 2.2, seed: 4,
});
world.style.transform = MDK.camCSS(cam, 1080, 1920);
// parallax: layer offset = -(cam.x - 540) * depth  (bg 0.08-0.25, fg 0.3-0.45)
```

## 2D: beat punches (music-led)
```js
const BM = MDK.beatMap(120, 0, 30);
const zoom = 1 + 0.012 * BM.pulse(t, 0.09) + 0.03 * BM.pulse(t, 0.14, 4); // every beat + every bar
```

## 3D (Three.js): low dolly → crane to top-down → tilt to frontal → orbit
```js
function camAt(t) {
  if (t < 6.7) return {
    pos:  MDK.track(t, [[0,[0.95,1.2,6.2]], [2.6,[0.9,2.5,4.7],E.cameraIO], [4.3,[X,15.5,0.4],E.dolly], [5.4,[X,14.2,0.4],E.cameraIO], [6.7,[X,3.2,12.6],E.cameraIO]]),
    look: MDK.track(t, [[0,[0.3,0,-6]],   [2.6,[0.55,0,-2.6],E.cameraIO], [4.3,[X,0,0],E.dolly], [5.4,[X,0.6,0],E.cameraIO], [6.7,[X,2.35,0],E.cameraIO]]),
    roll: MDK.track(t, [[0,4],[2.6,1.5,E.cameraIO],[4.3,0,E.cameraIO]]), fov: MDK.track(t, [[0,40],[4.3,34,E.cameraIO],[6.7,32,E.cameraIO]]) };
  const a = THREE.MathUtils.degToRad(MDK.lerp(0, -26, E.cameraIO(MDK.clamp((t - 6.7) / 1.7))));
  const R = MDK.lerp(12.6, 11.2, E.cameraIO(MDK.clamp((t - 6.7) / 1.7)));
  return { pos: [X + Math.sin(a) * R, 1.9, Math.cos(a) * R], look: [X, 2.35, 0], roll: 0, fov: 32 };
}
// apply: cam.position.set(...pos); cam.up.set(0,1,0); cam.lookAt(...look); cam.rotateZ(deg2rad(roll)); add 0.02-0.03 u fbm handheld
```
Top-down needs a small z offset (0.3–0.4) so `lookAt` has a defined "up". In 9:16 the horizontal FOV is ~0.56× the vertical — frame subjects by width.

## Through-screen transition (2D)
Zoom the camera until the device screen fills the viewport (`zoom = 1080 / screenWidth`), switch the screen content to the next scene's first frame while motion blur is maximal, then cut to the viewport-space scene on the hit frame.
