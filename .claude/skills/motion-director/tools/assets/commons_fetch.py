#!/usr/bin/env python3
"""Fetch REAL photos from Wikimedia Commons (official MediaWiki API, no key) with license metadata.

  python -I commons_fetch.py "<query>" <outdir> [--n 8] [--min-width 1800] [--width 2400] [--allow-sa]

* Keeps only licenses that allow commercial use AND modification without binding the ad:
  CC0, Public domain, CC BY (any version). CC BY-SA is skipped unless --allow-sa (share-alike may bind derivatives).
* manifest.json per file: title, artist, license, license_url, description page, attribution line.
* Downloads are untrusted data: decoded/verified with Pillow, re-encoded; nothing is executed.
* Look at sheet.jpg before using anything; avoid identifiable people (no model release on Commons).
"""
import argparse
import html
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = "motion-director-asset-fetch/1.0 (open-source video tooling; contact via repository)"
OK = re.compile(r"^(cc0|cc-zero|public domain|pd|cc by \d|cc-by-\d|cc by$|cc-by$)", re.I)


def get(url, timeout=60):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query"); ap.add_argument("out")
    ap.add_argument("--n", type=int, default=8); ap.add_argument("--min-width", type=int, default=1800)
    # --width must be a Wikimedia standard thumbnail width (...1280, 1920, 3840) or requests get throttled (429)
    ap.add_argument("--width", type=int, default=3840); ap.add_argument("--allow-sa", action="store_true")
    a = ap.parse_args()
    from PIL import Image
    os.makedirs(a.out, exist_ok=True)
    mpath = os.path.join(a.out, "manifest.json")
    manifest = json.load(open(mpath)) if os.path.exists(mpath) else []
    have = {m["id"] for m in manifest}
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": f"{a.query} filetype:bitmap",
              "gsrlimit": 40, "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": a.width}
    data = json.loads(get(API + "?" + urllib.parse.urlencode(params)))
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    kept = 0
    for p in pages:
        if kept >= a.n:
            break
        ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = strip(md.get("LicenseShortName", {}).get("value", ""))
        pid = str(p.get("pageid"))
        if pid in have or ii.get("mime") not in ("image/jpeg", "image/png", "image/webp") or (ii.get("width") or 0) < a.min_width:
            continue
        if not OK.match(lic) and not (a.allow_sa and re.match(r"^cc[ -]by[ -]sa", lic, re.I)):
            continue
        if re.search(r"\bsa\b|-sa", lic, re.I) and not a.allow_sa:
            continue
        try:
            raw = get(ii.get("thumburl") or ii["url"])
            im = Image.open(io.BytesIO(raw)); im.load()
        except Exception as e:  # noqa: BLE001
            print("skip", pid, e, file=sys.stderr); continue
        slug = "".join(ch if ch.isalnum() else "-" for ch in a.query.lower())[:28]
        fn = f"{slug}_{pid}.jpg"
        im.convert("RGB").save(os.path.join(a.out, fn), quality=93)
        artist = strip(md.get("Artist", {}).get("value", "")) or "autor desconhecido"
        manifest.append({"id": pid, "file": fn, "query": a.query, "title": p.get("title"), "artist": artist, "license": lic,
                         "license_url": strip(md.get("LicenseUrl", {}).get("value", "")), "landing_url": ii.get("descriptionurl"),
                         "source": "wikimedia_commons", "w": im.width, "h": im.height,
                         "attribution": f"{p.get('title', '').replace('File:', '')} — {artist} — {lic} — {ii.get('descriptionurl')}"})
        kept += 1
        print("kept", fn, im.width, im.height, lic)
        time.sleep(1.5)
    json.dump(manifest, open(mpath, "w"), indent=1, ensure_ascii=False)
    files = [os.path.join(a.out, m["file"]) for m in manifest if os.path.exists(os.path.join(a.out, m["file"]))]
    if files:
        th = []
        for f in files:
            im = Image.open(f).convert("RGB"); im.thumbnail((300, 300)); c = Image.new("RGB", (300, 300), (20, 20, 20)); c.paste(im, ((300 - im.width) // 2, (300 - im.height) // 2)); th.append(c)
        cols = 6; rows = (len(th) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 300, rows * 300))
        for i, c in enumerate(th):
            sheet.paste(c, ((i % cols) * 300, (i // cols) * 300))
        sheet.save(os.path.join(a.out, "sheet.jpg"), quality=85)
    print(f"{kept} new, {len(manifest)} total -> {mpath}")


if __name__ == "__main__":
    main()
