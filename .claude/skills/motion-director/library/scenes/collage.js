/* Reusable collage behaviours (deterministic). Load after mdk.js: <script src="/_lib/scenes/collage.js"></script>
 * MDKCollage.sticker(el, t, {t0, tOut, rot, depth, dir, cam})  born in place 0 -> 1.12 -> 1 (one frame apart), bob, parallax, accelerating exit
 * MDKCollage.slap(el, t, t0, rot)                               paper strip slapped onto the page (1.18 -> 1 in 0.22 s)
 * MDKCollage.cornerPin(w, h, quad)                              CSS matrix3d mapping a w x h element onto 4 screen points (TL,TR,BR,BL)
 * License: MIT (Eclyss). */
(function (root) {
  const { E, clamp, lerp } = root.MDK;
  function sticker(el, t, { t0 = 0, tOut = 1e9, rot = 0, depth = 0.3, dir = [1, 0], cam = { x: 540, y: 960 }, bob = 6, seed = 0 } = {}) {
    const k = t - t0;
    const born = k < 0 ? 0 : k < 0.034 ? 1.12 : lerp(1.12, 1, E.snapSettle(clamp((k - 0.034) / 0.35)));
    const out = E.hardExit(clamp((t - tOut) / 0.45));
    const b = Math.sin(t * 1.1 + seed * 7) * bob;
    el.style.opacity = k < 0 ? 0 : 1;
    el.style.transform = `translate(${-(cam.x - 540) * depth + dir[0] * out * 900}px,${-(cam.y - 960) * depth + dir[1] * out * 900 + b}px) rotate(${rot + out * dir[0] * 25}deg) scale(${born})`;
  }
  function slap(el, t, t0, rot = 0) {
    const k = t - t0;
    el.style.opacity = k < 0 ? 0 : 1;
    el.style.transform = `rotate(${rot}deg) scale(${k < 0 ? 1.2 : lerp(1.18, 1, E.snapSettle(clamp(k / 0.22)))})`;
  }
  // homography from the unit rectangle to quad, returned as CSS matrix3d (transform-origin must be 0 0)
  function cornerPin(w, h, q) {
    const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q;
    const dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3;
    const det = dx1 * dy2 - dx2 * dy1;
    const g = (dx3 * dy2 - dx2 * dy3) / det, hh = (dx1 * dy3 - dx3 * dy1) / det;
    const a = x1 - x0 + g * x1, b = x3 - x0 + hh * x3, c = x0, d = y1 - y0 + g * y1, e = y3 - y0 + hh * y3, f = y0;
    // scale unit square to w x h
    const m = [a / w, d / w, 0, g / w, b / h, e / h, 0, hh / h, 0, 0, 1, 0, c, f, 0, 1];
    return `matrix3d(${m.map((v) => +v.toFixed(10)).join(',')})`;
  }
  root.MDKCollage = { sticker, slap, cornerPin };
})(window);
