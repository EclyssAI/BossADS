#!/usr/bin/env python3
"""Collage & image-treatment toolkit for real photos (Pillow + OpenCV + rembg/U2Net, all MIT/BSD/Apache).

Subcommands (all deterministic; seeds fixed):
  cutout  <in> <out.png> [--model isnet-general-use] [--sticker 14] [--trim]   background removal (+ white paper-sticker border)
  torn    <in> <out.png> [--edge 26] [--seed 3] [--border 16]                  torn-paper edge with a white fibrous margin
  duotone <in> <out> --dark #101013 --light #ff795f [--mid #7865ac]            luminance mapped onto brand colours
  grade   <in> <out> [--shadows #2a1f45] [--highlights #ffb199] [--amount .35] [--contrast 1.12] [--grain 6]
  halftone <in> <out.png> [--cell 10] [--angle 22] [--color #101013]           print dot screen (alpha png)
  screen  <device.jpg> <content.png> <out.png> --quad x1,y1,x2,y2,x3,y3,x4,y4 perspective-fit content into a real screen
  crop    <in> <out> --aspect 9:16 [--focus 0.5,0.5] [--width 1440]          art-direct a crop around a focal point
Inputs are untrusted data: only decoded as images, never executed.
"""
import argparse
import sys

import cv2
import numpy as np
from PIL import Image, ImageFilter


def hexrgb(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def load(p, mode="RGB"):
    return Image.open(p).convert(mode)


def value_noise(h, w, scale, seed):
    rng = np.random.default_rng(seed)
    gh, gw = int(h / scale) + 3, int(w / scale) + 3
    g = rng.random((gh, gw)).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


def cmd_cutout(a):
    from rembg import new_session, remove
    im = load(a.inp, "RGB")
    sess = new_session(a.model)
    out = remove(im, session=sess, post_process_mask=True)
    alpha = np.array(out)[..., 3]
    if a.trim:
        ys, xs = np.where(alpha > 8)
        if len(xs):
            pad = a.sticker + 8
            x0, x1, y0, y1 = max(0, xs.min() - pad), min(alpha.shape[1], xs.max() + pad), max(0, ys.min() - pad), min(alpha.shape[0], ys.max() + pad)
            out = out.crop((x0, y0, x1, y1)); alpha = np.array(out)[..., 3]
    if a.sticker:
        # paper sticker: dilate the matte, fill white, put the subject on top
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (a.sticker * 2 + 1, a.sticker * 2 + 1))
        m = cv2.dilate((alpha > 40).astype(np.uint8) * 255, k)
        m = cv2.GaussianBlur(m, (5, 5), 0)
        base = Image.new("RGBA", out.size, (246, 244, 238, 0)); base.putalpha(Image.fromarray(m))
        base.alpha_composite(out); out = base
    out.save(a.out)
    print("cutout ->", a.out, out.size)


def cmd_torn(a):
    im = load(a.inp, "RGBA"); w, h = im.size
    b = a.border
    canvas = Image.new("RGBA", (w + 2 * b, h + 2 * b), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:h + 2 * b, 0:w + 2 * b].astype(np.float32)
    d = np.minimum.reduce([xx, yy, (w + 2 * b - 1) - xx, (h + 2 * b - 1) - yy])
    n = value_noise(h + 2 * b, w + 2 * b, 18, a.seed) * 0.7 + value_noise(h + 2 * b, w + 2 * b, 5, a.seed + 1) * 0.3
    edge = a.edge * n
    paper = (d > edge).astype(np.float32)
    inner = (d > edge + b * 0.9 + 6 * value_noise(h + 2 * b, w + 2 * b, 9, a.seed + 2)).astype(np.float32)
    paper_rgb = np.dstack([np.full_like(paper, 247), np.full_like(paper, 244), np.full_like(paper, 236)])
    fib = value_noise(h + 2 * b, w + 2 * b, 2, a.seed + 5)[..., None] * 14
    pr = Image.fromarray(np.clip(paper_rgb - fib, 0, 255).astype(np.uint8))
    pr.putalpha(Image.fromarray((paper * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)))
    canvas.alpha_composite(pr)
    photo = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); photo.paste(im, (b, b))
    pa = np.array(photo)[..., 3].astype(np.float32) * inner
    photo.putalpha(Image.fromarray(pa.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)))
    canvas.alpha_composite(photo)
    canvas.save(a.out); print("torn ->", a.out)


def cmd_duotone(a):
    im = np.array(load(a.inp, "L")).astype(np.float32) / 255
    stops = [hexrgb(a.dark)] + ([hexrgb(a.mid)] if a.mid else []) + [hexrgb(a.light)]
    pos = np.linspace(0, 1, len(stops))
    out = np.zeros(im.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(im, pos, [s[c] for s in stops])
    Image.fromarray(out.astype(np.uint8)).save(a.out); print("duotone ->", a.out)


def cmd_grade(a):
    im = np.array(load(a.inp, "RGB")).astype(np.float32) / 255
    im = np.clip((im - 0.5) * a.contrast + 0.5, 0, 1)
    lum = im @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    sh, hi = hexrgb(a.shadows) / 255, hexrgb(a.highlights) / 255
    ws = ((1 - lum) ** 2)[..., None]; wh = (lum ** 2)[..., None]
    toned = im * (1 - a.amount) + a.amount * (im * (1 - ws - wh) + (ws * sh + wh * hi) * 0.5 + im * 0.5 * (ws + wh))
    rng = np.random.default_rng(7)
    toned = toned + rng.normal(0, a.grain / 255, toned.shape[:2])[..., None]
    Image.fromarray((np.clip(toned, 0, 1) * 255).astype(np.uint8)).save(a.out, quality=94); print("grade ->", a.out)


def cmd_halftone(a):
    im = np.array(load(a.inp, "L")).astype(np.float32) / 255
    h, w = im.shape; c = a.cell
    M = cv2.getRotationMatrix2D((w / 2, h / 2), a.angle, 1.0)
    rot = cv2.warpAffine(im, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
    small = cv2.resize(rot, (w // c, h // c), interpolation=cv2.INTER_AREA)
    yy, xx = np.mgrid[0:h, 0:w]
    cy, cx = (yy // c).clip(0, small.shape[0] - 1), (xx // c).clip(0, small.shape[1] - 1)
    r = (1 - small[cy, cx]) ** 0.8 * c * 0.72
    dist = np.hypot((xx % c) - c / 2, (yy % c) - c / 2)
    dots = np.clip(r - dist + 0.5, 0, 1)
    Mi = cv2.getRotationMatrix2D((w / 2, h / 2), -a.angle, 1.0)
    dots = cv2.warpAffine(dots, Mi, (w, h))
    col = hexrgb(a.color)
    out = np.dstack([np.full((h, w), col[0]), np.full((h, w), col[1]), np.full((h, w), col[2]), dots * 255]).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(a.out); print("halftone ->", a.out)


def cmd_screen(a):
    dev = load(a.device, "RGBA"); con = load(a.content, "RGBA")
    q = np.array([float(v) for v in a.quad.split(",")], np.float32).reshape(4, 2)
    src = np.array([[0, 0], [con.width, 0], [con.width, con.height], [0, con.height]], np.float32)
    H = cv2.getPerspectiveTransform(src, q)
    warped = cv2.warpPerspective(np.array(con), H, dev.size, flags=cv2.INTER_LANCZOS4)
    out = dev.copy(); out.alpha_composite(Image.fromarray(warped, "RGBA"))
    out.save(a.out); print("screen ->", a.out)


def cmd_crop(a):
    im = load(a.inp, "RGB"); W, H = im.size
    aw, ah = [float(x) for x in a.aspect.split(":")]
    fx, fy = [float(x) for x in a.focus.split(",")]
    if W / H > aw / ah:
        ch, cw = H, int(H * aw / ah)
    else:
        cw, ch = W, int(W * ah / aw)
    x0 = int(np.clip(fx * W - cw / 2, 0, W - cw)); y0 = int(np.clip(fy * H - ch / 2, 0, H - ch))
    out = im.crop((x0, y0, x0 + cw, y0 + ch))
    if a.width and out.width > a.width:
        out = out.resize((a.width, int(a.width * ch / cw)), Image.LANCZOS)
    out.save(a.out, quality=94); print("crop ->", a.out, out.size)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("cutout"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--model", default="isnet-general-use"); p.add_argument("--sticker", type=int, default=0); p.add_argument("--trim", action="store_true"); p.set_defaults(f=cmd_cutout)
    p = sp.add_parser("torn"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--edge", type=float, default=26); p.add_argument("--seed", type=int, default=3); p.add_argument("--border", type=int, default=16); p.set_defaults(f=cmd_torn)
    p = sp.add_parser("duotone"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--dark", default="#101013"); p.add_argument("--light", default="#ff795f"); p.add_argument("--mid", default=""); p.set_defaults(f=cmd_duotone)
    p = sp.add_parser("grade"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--shadows", default="#2a1f45"); p.add_argument("--highlights", default="#ffb199"); p.add_argument("--amount", type=float, default=0.35); p.add_argument("--contrast", type=float, default=1.12); p.add_argument("--grain", type=float, default=6); p.set_defaults(f=cmd_grade)
    p = sp.add_parser("halftone"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--cell", type=int, default=10); p.add_argument("--angle", type=float, default=22); p.add_argument("--color", default="#101013"); p.set_defaults(f=cmd_halftone)
    p = sp.add_parser("screen"); p.add_argument("device"); p.add_argument("content"); p.add_argument("out"); p.add_argument("--quad", required=True); p.set_defaults(f=cmd_screen)
    p = sp.add_parser("crop"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--aspect", default="9:16"); p.add_argument("--focus", default="0.5,0.5"); p.add_argument("--width", type=int, default=1440); p.set_defaults(f=cmd_crop)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
