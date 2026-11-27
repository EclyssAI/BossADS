#!/usr/bin/env python3
"""Fetch REAL, commercially usable, editable photos from Openverse (official public API, no key).

  python -I openverse_fetch.py "<query>" <outdir> [--n 12] [--min-width 1600] [--licenses cc0,pdm,by] [--source wikimedia,flickr]

* Only licenses that allow commercial use AND modification (collage, cutout, grading): cc0, pdm, by.
  by-nd (no derivatives) and by-sa (share-alike would bind the ad) are excluded on purpose.
* Writes <outdir>/manifest.json with title, creator, license, license_url, landing page and a ready attribution
  line for every file (CC BY requires credit: put it in the post caption / description).
* Every download is verified as a real image with Pillow (decoded, size checked) before it is kept: downloads are
  untrusted data. Builds <outdir>/sheet.jpg so a human/agent LOOKS at the candidates before using any.
* Never pick photos of identifiable people for ads without a model release; prefer objects, places, hands.
"""
import argparse
import io
import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://api.openverse.org/v1/images/"
UA = "motion-director-asset-fetch/1.0"


def get(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query"); ap.add_argument("out")
    ap.add_argument("--n", type=int, default=12); ap.add_argument("--min-width", type=int, default=1600)
    ap.add_argument("--licenses", default="cc0,pdm,by"); ap.add_argument("--source", default="")
    ap.add_argument("--aspect", default="", help="tall|wide|square")
    a = ap.parse_args()
    from PIL import Image
    os.makedirs(a.out, exist_ok=True)
    mpath = os.path.join(a.out, "manifest.json")
    manifest = json.load(open(mpath)) if os.path.exists(mpath) else []
    have = {m["id"] for m in manifest}
    params = {"q": a.query, "license": a.licenses, "page_size": 20, "mature": "false"}
    if a.source:
        params["source"] = a.source
    if a.aspect:
        params["aspect_ratio"] = a.aspect
    data = json.loads(get(API + "?" + urllib.parse.urlencode(params)))
    kept = 0
    for r in data.get("results", []):
        if kept >= a.n:
            break
        if r["id"] in have or (r.get("width") or 0) < a.min_width or r["license"] not in a.licenses.split(","):
            continue
        try:
            raw = get(r["url"])
            im = Image.open(io.BytesIO(raw)); im.load()
        except Exception as e:  # noqa: BLE001
            print("skip", r["id"], e, file=sys.stderr); continue
        if im.width < a.min_width:
            continue
        slug = "".join(ch if ch.isalnum() else "-" for ch in a.query.lower())[:30]
        fn = f"{slug}_{r['id'][:8]}.jpg"
        im.convert("RGB").save(os.path.join(a.out, fn), quality=93)
        lic = f"CC {r['license'].upper()} {r.get('license_version') or ''}".strip() if r["license"] not in ("cc0", "pdm") else r["license"].upper()
        manifest.append({"id": r["id"], "file": fn, "query": a.query, "title": r.get("title"), "creator": r.get("creator"),
                         "license": r["license"], "license_version": r.get("license_version"), "license_url": r.get("license_url"),
                         "landing_url": r.get("foreign_landing_url"), "source": r.get("source"), "w": im.width, "h": im.height,
                         "attribution": f"\"{r.get('title') or 'Untitled'}\" por {r.get('creator') or 'autor desconhecido'} — {lic} — {r.get('foreign_landing_url')}"})
        kept += 1
        print("kept", fn, im.width, im.height, r["license"])
    json.dump(manifest, open(mpath, "w"), indent=1, ensure_ascii=False)
    # contact sheet of everything in the manifest
    files = [os.path.join(a.out, m["file"]) for m in manifest if os.path.exists(os.path.join(a.out, m["file"]))]
    if files:
        th = []
        for f in files:
            im = Image.open(f).convert("RGB"); im.thumbnail((300, 300)); c = Image.new("RGB", (300, 300), (20, 20, 20)); c.paste(im, ((300 - im.width) // 2, (300 - im.height) // 2)); th.append(c)
        cols = 6; rows = (len(th) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 300, rows * 300), (0, 0, 0))
        for i, c in enumerate(th):
            sheet.paste(c, ((i % cols) * 300, (i // cols) * 300))
        sheet.save(os.path.join(a.out, "sheet.jpg"), quality=85)
    print(f"{kept} new, {len(manifest)} total -> {mpath}")


if __name__ == "__main__":
    main()
