#!/usr/bin/env python3
"""Prepare the REAL assets used by the qualification films (reproducible).

  python -I prepare.py <pool_dir> <out_dir>

pool_dir = photos fetched with .claude/skills/motion-director/tools/assets/commons_fetch.py (manifest.json inside).
Outputs processed derivatives + credits.json (CC BY requires attribution and noting changes).
All sources: Wikimedia Commons, licences CC0 / Public domain / CC BY 2.0-4.0 (commercial use + modification allowed).
No third-party brand marks on purpose (unbranded controller, no Apple/Sony/Microsoft/Logitech logos visible).
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageFilter

POOL, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
COLLAGE = os.path.abspath(os.path.join(HERE, "../../../.claude/skills/motion-director/tools/assets/collage.py"))
PY = sys.executable
man = {m["file"]: m for m in json.load(open(os.path.join(POOL, "manifest.json")))}
credits = []


def src(name):
    return os.path.join(POOL, name)


def credit(name, used_as, changes):
    m = man[name]
    credits.append({"file": name, "used_as": used_as, "changes": changes, "title": m["title"], "author": m["artist"],
                    "license": m["license"], "license_url": m["license_url"], "source": m["landing_url"]})


def run(*args):
    subprocess.run([PY, "-I", COLLAGE, *args], check=True)


def grade_np(im, sh=(42, 31, 69), hi=(255, 177, 153), amount=0.35, contrast=1.1):
    x = np.asarray(im).astype(np.float32) / 255
    x = np.clip((x - 0.5) * contrast + 0.5, 0, 1)
    lum = x @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    ws, wh = ((1 - lum) ** 2)[..., None], (lum ** 2)[..., None]
    t = x * (1 - amount) + amount * (x * (1 - ws - wh) + (ws * np.array(sh) / 255 + wh * np.array(hi) / 255) * 0.5 + x * 0.5 * (ws + wh))
    return Image.fromarray((np.clip(t, 0, 1) * 255).astype(np.uint8))


# 1) background: real crumpled paper, pushed to ink (texture survives as relief)
p = Image.open(src("paper-texture_40532821.jpg")).convert("L")
p = p.crop((0, 0, int(p.height * 9 / 16), p.height)).resize((1080, 1920), Image.LANCZOS)
a = np.asarray(p).astype(np.float32) / 255
a = (a - a.mean()) / (a.std() + 1e-6)
ink = np.array([16, 16, 19], np.float32); lift = np.array([58, 50, 72], np.float32)
bg = ink + (lift - ink) * np.clip(0.5 + 0.28 * a, 0, 1)[..., None]
Image.fromarray(bg.astype(np.uint8)).save(os.path.join(OUT, "bg_paper_ink.jpg"), quality=92)
credit("paper-texture_40532821.jpg", "fundo (textura de papel amassado)", "recorte 9:16, dessaturado, mapeado para tons de tinta da marca")

# 2) the live: night highway light trails, cropped below the overpass (no signage/text), warm brand grade
im = Image.open(src("highway-night-light-trails_149497397.jpg")).convert("RGB")
W, H = im.size
live = im.crop((int(W * 0.30), int(H * 0.53), int(W * 0.30) + int(H * 0.47 * 16 / 9), H))
live = grade_np(live.resize((1920, 1080), Image.LANCZOS), sh=(40, 24, 70), hi=(255, 170, 140), amount=0.3, contrast=1.08)
live.save(os.path.join(OUT, "live_trails.jpg"), quality=93)
credit("highway-night-light-trails_149497397.jpg", "a 'live' (quadro 16:9 e corte vertical)", "recorte abaixo do viaduto (sem textos), color grade na paleta da marca")
im = Image.open(src("highway-night-light-trails_149199705.jpg")).convert("RGB"); W, H = im.size
alt = im.crop((int(W * 0.25), int(H * 0.52), int(W * 0.25) + int(H * 0.48 * 16 / 9), H))
grade_np(alt.resize((1920, 1080), Image.LANCZOS), sh=(36, 30, 80), hi=(164, 229, 220), amount=0.32).save(os.path.join(OUT, "live_trails_b.jpg"), quality=93)
credit("highway-night-light-trails_149199705.jpg", "segundo momento da live", "recorte sem textos, grade turquesa/violeta")

# 3) palms: real silhouettes cut out (parallax foreground)
for name, out in (("palm-tree-silhouette-sunset_173023461.jpg", "palm_a.png"), ("palm-tree-silhouette-sunset_173023459.jpg", "palm_b.png")):
    im = Image.open(src(name)).convert("RGB"); im.thumbnail((1600, 2400)); tmp = os.path.join(OUT, "_tmp.jpg"); im.save(tmp, quality=95)
    run("cutout", tmp, os.path.join(OUT, out), "--trim")
    credit(name, "palmeiras recortadas (primeiro plano em parallax)", "recorte de fundo (rembg/IS-Net), redimensionado")
os.remove(os.path.join(OUT, "_tmp.jpg"))

# 4) unbranded red controller as a paper sticker
im = Image.open(src("gamepad-controller_140621235.jpg")).convert("RGB"); im.thumbnail((1800, 1800)); tmp = os.path.join(OUT, "_c.jpg"); im.save(tmp, quality=95)
run("cutout", tmp, os.path.join(OUT, "controller_sticker.png"), "--sticker", "14", "--trim"); os.remove(tmp)
credit("gamepad-controller_140621235.jpg", "adesivo de colagem (controle)", "recorte de fundo + borda de papel")

# 5) streamer desk (RGB) as a torn photo
im = Image.open(src("computer-keyboard-rgb_189333268.jpg")).convert("RGB"); W, H = im.size
desk = grade_np(im.crop((int(W * 0.18), 0, int(W * 0.18) + int(H * 1.25), H)).resize((1000, 800), Image.LANCZOS), amount=0.2)
tmp = os.path.join(OUT, "_d.png"); desk.save(tmp)
run("torn", tmp, os.path.join(OUT, "desk_torn.png"), "--edge", "22", "--seed", "4", "--border", "18"); os.remove(tmp)
credit("computer-keyboard-rgb_189333268.jpg", "foto rasgada (setup de live)", "recorte, grade leve, borda de papel rasgado")

# 6) paper strips for collage typography (real paper, torn)
p = Image.open(src("paper-texture_40532730.jpg")).convert("RGB"); W, H = p.size
for i, (y, out) in enumerate(((0.2, "strip_a.png"), (0.55, "strip_b.png"))):
    s = p.crop((int(W * 0.1), int(H * y), int(W * 0.1) + 2400, int(H * y) + 520)).resize((1200, 260), Image.LANCZOS)
    s = Image.fromarray(np.clip(np.asarray(s).astype(np.float32) * 0.25 + np.array([244, 243, 239]) * 0.75, 0, 255).astype(np.uint8))
    tmp = os.path.join(OUT, "_s.png"); s.save(tmp)
    run("torn", tmp, os.path.join(OUT, out), "--edge", "14", "--seed", str(10 + i), "--border", "6"); os.remove(tmp)
credit("paper-texture_40532730.jpg", "faixas de papel (tipografia em colagem)", "recortes, clareado para papel off-white, borda rasgada")

# 7) LA skyline at dusk with a real palm (CC0): vertical crop for the extra cuts
im = Image.open(src("los-angeles-skyline-dusk_75837175.jpg")).convert("RGB"); W, H = im.size
v = im.crop((int(W * 0.18), int(H * 0.12), int(W * 0.18) + int(H * 0.80 * 9 / 16), int(H * 0.92)))
grade_np(v.resize((1080, 1920), Image.LANCZOS), sh=(40, 28, 72), hi=(255, 180, 150), amount=0.33).save(os.path.join(OUT, "la_palm_vertical.jpg"), quality=93)
credit("los-angeles-skyline-dusk_75837175.jpg", "corte extra (skyline com palmeira)", "recorte vertical 9:16, color grade na paleta da marca")
im = Image.open(src("miami-ocean-drive-neon-night_175919926.jpg")).convert("RGB"); W, H = im.size
v = im.crop((int(W * 0.36), 0, int(W * 0.36) + int(H * 0.70 * 9 / 16), int(H * 0.70)))  # stop above the hotel sign (no real business name)
grade_np(v.resize((1080, 1920), Image.LANCZOS), sh=(30, 26, 70), hi=(255, 190, 170), amount=0.25).save(os.path.join(OUT, "neon_vertical.jpg"), quality=93)
credit("miami-ocean-drive-neon-night_175919926.jpg", "corte extra (fachada neon)", "recorte vertical 9:16, color grade")
p = Image.open(src("paper-texture_40532821.jpg")).convert("RGB")
p = p.crop((0, 0, int(p.height * 9 / 16), p.height)).resize((1080, 1920), Image.LANCZOS)
light = np.asarray(p).astype(np.float32) * 0.18 + np.array([244, 243, 239]) * 0.82
Image.fromarray(np.clip(light, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "bg_paper_light.jpg"), quality=92)

# 8) torn prints of graded photos (Beat Sync steps)
im = Image.open(os.path.join(OUT, "live_trails.jpg")); im.crop((300, 80, 1500, 1000)).resize((900, 690)).save(os.path.join(OUT, "_t.png"))
run("torn", os.path.join(OUT, "_t.png"), os.path.join(OUT, "trails_torn.png"), "--seed", "21", "--border", "16")
im = Image.open(os.path.join(OUT, "la_palm_vertical.jpg")); im.crop((80, 250, 1000, 1450)).resize((690, 900)).save(os.path.join(OUT, "_t.png"))
run("torn", os.path.join(OUT, "_t.png"), os.path.join(OUT, "palm_torn.png"), "--seed", "22", "--border", "16")
os.remove(os.path.join(OUT, "_t.png"))

json.dump(credits, open(os.path.join(OUT, "credits.json"), "w"), indent=1, ensure_ascii=False)
with open(os.path.join(OUT, "CREDITS.md"), "w") as f:
    f.write("# Créditos dos assets reais (obrigatório para CC BY: citar autor, licença, fonte e indicar alterações)\n\n")
    for c in credits:
        f.write(f"- **{c['used_as']}** — {c['title']} — {c['author']} — {c['license']} ({c['license_url']}) — {c['source']} — alterações: {c['changes']}\n")
print("assets ->", OUT, len(credits), "credits")
