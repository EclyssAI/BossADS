#!/usr/bin/env python3
"""Motion Director — video analyzer (reference decomposition AND render QA).

Measures what the eye judges, so critiques are grounded in numbers:
  * cuts / shot lengths            (PySceneDetect ContentDetector)
  * motion energy per frame        (mean |frame diff|, 0-255 on 160px gray)
  * global camera estimate         (Farneback flow -> median pan dx/dy, zoom via divergence)
  * move-shape classification      (per motion event: attack ratio -> ease-out / ease-in / in-out / linear)
  * mechanical-motion ratio        (share of moving frames whose speed is flat = linear tween signature)
  * dead-frame ratio               (frames with ~zero motion outside designed holds)
  * palette                        (k-means on sampled pixels)
  * audio: tempo, beats, onsets, cut->onset sync offsets, loudness proxy

Usage:  python -I analyze_video.py <video> <outdir> [--label NAME]
Writes <outdir>/<label>.json, <label>_sheet.jpg (contact sheet), <label>_energy.png (energy plot).
Never executes anything from the analysed file; safe on untrusted media.
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np


def ffprobe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration:stream=codec_type,width,height,r_frame_rate",
         "-of", "json", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def detect_cuts(path):
    try:
        from scenedetect import ContentDetector, detect
        scenes = detect(path, ContentDetector(threshold=27.0, min_scene_len=4))
        return [s[0].get_seconds() for s in scenes[1:]]
    except Exception as e:  # pragma: no cover
        print("scenedetect failed:", e, file=sys.stderr)
        return []


def frame_metrics(path, width=160):
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev = None
    energy, pan_x, pan_y, zoom, lum, sat = [], [], [], [], [], []
    samples = []
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        h, w = fr.shape[:2]
        small = cv2.resize(fr, (width, int(h * width / w)), interpolation=cv2.INTER_AREA)
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
        lum.append(float(gray.mean()))
        sat.append(float(hsv[..., 1].mean()))
        if i % max(1, int(fps // 2)) == 0:
            samples.append(small.reshape(-1, 3)[::7])
        if prev is not None:
            energy.append(float(np.abs(gray.astype(np.int16) - prev.astype(np.int16)).mean()))
            flow = cv2.calcOpticalFlowFarneback(prev, gray, None, 0.5, 3, 15, 3, 5, 1.2, 0)
            fx, fy = flow[..., 0], flow[..., 1]
            pan_x.append(float(np.median(fx)))
            pan_y.append(float(np.median(fy)))
            gy, gx = np.mgrid[0:gray.shape[0], 0:gray.shape[1]]
            cx, cy = gray.shape[1] / 2, gray.shape[0] / 2
            rx, ry = gx - cx, gy - cy
            denom = (rx * rx + ry * ry).sum() + 1e-6
            zoom.append(float(((fx * rx + fy * ry).sum()) / denom))  # radial expansion rate
        else:
            energy.append(0.0); pan_x.append(0.0); pan_y.append(0.0); zoom.append(0.0)
        prev = gray
        i += 1
    cap.release()
    pix = np.concatenate(samples) if samples else np.zeros((1, 3), np.uint8)
    return fps, np.array(energy), np.array(pan_x), np.array(pan_y), np.array(zoom), np.array(lum), np.array(sat), pix


def palette(pix, k=6):
    data = pix.astype(np.float32)
    if len(data) < k:
        return []
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    _, labels, centers = cv2.kmeans(data, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    counts = np.bincount(labels.flatten(), minlength=k)
    order = np.argsort(-counts)
    out = []
    for j in order:
        b, g, r = centers[j]
        out.append({"hex": "#%02x%02x%02x" % (int(r), int(g), int(b)), "share": round(float(counts[j] / counts.sum()), 3)})
    return out


def motion_events(energy, fps, cuts_f, thresh=None):
    """Split the energy curve into motion events (contiguous above-threshold runs, cut frames excluded)
    and classify the velocity shape of each."""
    e = energy.copy()
    for c in cuts_f:  # remove cut spikes
        for d in (-1, 0, 1):
            if 0 <= c + d < len(e):
                e[c + d] = np.nan
    valid = e[~np.isnan(e)]
    if thresh is None:
        thresh = max(0.6, float(np.percentile(valid, 40)) if len(valid) else 0.6)
    ev, start = [], None
    for i, v in enumerate(np.nan_to_num(e, nan=0.0)):
        if v > thresh and start is None:
            start = i
        elif v <= thresh and start is not None:
            if i - start >= 4:
                ev.append((start, i))
            start = None
    if start is not None and len(e) - start >= 4:
        ev.append((start, len(e)))
    out = []
    for s, t in ev:
        seg = np.nan_to_num(e[s:t], nan=0.0)
        n = len(seg)
        pk = int(np.argmax(seg))
        attack = pk / max(1, n - 1)
        cv = float(seg.std() / (seg.mean() + 1e-6))  # flatness: low cv => constant speed (linear)
        if cv < 0.18 and n >= 8:
            shape = "linear/mechanical"
        elif attack < 0.3:
            shape = "ease-out (front-loaded)"
        elif attack > 0.7:
            shape = "ease-in (back-loaded)"
        else:
            shape = "ease-in-out"
        out.append({"t0": round(s / fps, 3), "t1": round(t / fps, 3), "frames": n,
                    "attack_ratio": round(attack, 2), "speed_cv": round(cv, 2), "shape": shape,
                    "peak_energy": round(float(seg.max()), 2)})
    return out


def audio_metrics(path, cuts, fps):
    try:
        import librosa
    except ImportError:
        return None
    tmp = path + ".analysis.wav"
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "22050", tmp])
    if r.returncode != 0 or not os.path.exists(tmp):
        return None
    try:
        y, sr = librosa.load(tmp, sr=22050)
    finally:
        os.remove(tmp)
    if len(y) < sr // 2 or float(np.abs(y).max()) < 1e-4:
        return {"silent": True}
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    beat_t = librosa.frames_to_time(beats, sr=sr)
    onset_t = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
    rms = librosa.feature.rms(y=y)[0]
    def nearest(arr, t):
        return float(arr[np.argmin(np.abs(arr - t))] - t) if len(arr) else None
    cut_sync = [{"cut": round(c, 3), "to_onset_ms": round(1000 * nearest(onset_t, c), 1) if len(onset_t) else None,
                 "to_beat_ms": round(1000 * nearest(beat_t, c), 1) if len(beat_t) else None} for c in cuts]
    within = [abs(x["to_onset_ms"]) <= 1000 / fps * 1.5 for x in cut_sync if x["to_onset_ms"] is not None]
    return {
        "tempo_bpm": round(float(np.atleast_1d(tempo)[0]), 1),
        "beats": [round(float(b), 3) for b in beat_t],
        "onsets": [round(float(o), 3) for o in onset_t],
        "rms_db_mean": round(float(20 * np.log10(rms.mean() + 1e-9)), 1),
        "rms_db_peak": round(float(20 * np.log10(rms.max() + 1e-9)), 1),
        "cut_sync": cut_sync,
        "cuts_on_onset_ratio": round(sum(within) / len(within), 2) if within else None,
    }


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    def grab(key):
        idx = txt.rfind(key)
        if idx < 0:
            return None
        try:
            return float(txt[idx + len(key):].split()[0])
        except ValueError:
            return None
    return {"integrated_lufs": grab("I:"), "true_peak_dbtp": grab("Peak:"), "lra": grab("LRA:")}


def sheet(path, out, dur, cols=6, rows=4, width=300):
    n = cols * rows
    fps = n / max(dur, 0.1)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-vf",
                    f"fps={fps:.5f},scale={width}:-2,drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile={cols}x{rows}",
                    "-frames:v", "1", "-q:v", "3", out])


def energy_plot(energy, fps, cuts, out, beats=None):
    h, w = 220, 1200
    img = np.full((h, w, 3), 18, np.uint8)
    n = len(energy)
    if n < 2:
        return
    m = max(1e-6, float(np.percentile(energy, 99)))
    pts = [(int(i * (w - 1) / (n - 1)), int(h - 10 - min(1.0, energy[i] / m) * (h - 30))) for i in range(n)]
    if beats:
        for b in beats:
            x = int(b * fps * (w - 1) / (n - 1)); cv2.line(img, (x, 0), (x, h), (70, 70, 40), 1)
    for c in cuts:
        x = int(c * fps * (w - 1) / (n - 1)); cv2.line(img, (x, 0), (x, h), (40, 40, 200), 1)
    cv2.polylines(img, [np.array(pts, np.int32)], False, (120, 230, 120), 1)
    cv2.putText(img, "motion energy (green) | cuts (red) | beats (olive)", (8, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
    cv2.imwrite(out, img)


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    path, outdir = sys.argv[1], sys.argv[2]
    label = sys.argv[sys.argv.index("--label") + 1] if "--label" in sys.argv else os.path.splitext(os.path.basename(path))[0]
    os.makedirs(outdir, exist_ok=True)
    info = ffprobe(path)
    dur = float(info["format"]["duration"])
    cuts = detect_cuts(path)
    fps, energy, px, py, zm, lum, sat, pix = frame_metrics(path)
    cuts_f = [int(round(c * fps)) for c in cuts]
    bounds = [0.0] + cuts + [dur]
    shots = [round(bounds[i + 1] - bounds[i], 3) for i in range(len(bounds) - 1)]
    events = motion_events(energy, fps, cuts_f)
    moving = energy > max(0.6, np.percentile(energy, 40))
    # mechanical ratio: frames inside events classified linear
    lin_frames = sum(e["frames"] for e in events if e["shape"].startswith("linear"))
    ev_frames = sum(e["frames"] for e in events) or 1
    still = energy < 0.15
    # longest still run (dead air)
    longest, run = 0, 0
    for s in still:
        run = run + 1 if s else 0
        longest = max(longest, run)
    pan_speed = np.hypot(px, py)
    audio = audio_metrics(path, cuts, fps)
    res = {
        "file": os.path.basename(path), "duration_s": round(dur, 3), "fps": round(fps, 3),
        "streams": [{k: s.get(k) for k in ("codec_type", "width", "height", "r_frame_rate")} for s in info["streams"]],
        "cuts_s": [round(c, 3) for c in cuts], "shot_lengths_s": shots,
        "avg_shot_s": round(float(np.mean(shots)), 3), "median_shot_s": round(float(np.median(shots)), 3),
        "motion": {
            "energy_mean": round(float(energy.mean()), 3), "energy_p95": round(float(np.percentile(energy, 95)), 3),
            "moving_ratio": round(float(moving.mean()), 3),
            "still_ratio": round(float(still.mean()), 3), "longest_still_s": round(longest / fps, 3),
            "mechanical_ratio": round(lin_frames / ev_frames, 3),
            "camera_pan_px_per_frame_p90": round(float(np.percentile(pan_speed, 90)), 3),
            "camera_zoom_rate_p90": round(float(np.percentile(np.abs(zm), 90)), 5),
            "events": events,
            "shape_histogram": {s: sum(1 for e in events if e["shape"] == s) for s in sorted({e["shape"] for e in events})},
        },
        "look": {"luma_mean": round(float(lum.mean()), 1), "luma_std_over_time": round(float(lum.std()), 1),
                 "saturation_mean": round(float(sat.mean()), 1), "palette": palette(pix)},
        "audio": audio,
        "loudness": loudness(path) if any(s.get("codec_type") == "audio" for s in info["streams"]) else None,
    }
    with open(os.path.join(outdir, f"{label}.json"), "w") as f:
        json.dump(res, f, indent=1)
    sheet(path, os.path.join(outdir, f"{label}_sheet.jpg"), dur)
    energy_plot(energy, fps, cuts, os.path.join(outdir, f"{label}_energy.png"), (audio or {}).get("beats"))
    m = res["motion"]
    print(f"{label}: {dur:.2f}s {fps:.0f}fps cuts={len(cuts)} avg_shot={res['avg_shot_s']}s "
          f"moving={m['moving_ratio']} still_max={m['longest_still_s']}s mechanical={m['mechanical_ratio']} "
          f"shapes={m['shape_histogram']} tempo={(audio or {}).get('tempo_bpm')} "
          f"cut_sync={(audio or {}).get('cuts_on_onset_ratio')} lufs={(res['loudness'] or {}).get('integrated_lufs')}")


if __name__ == "__main__":
    main()
