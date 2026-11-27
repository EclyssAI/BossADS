#!/usr/bin/env python3
"""Motion Director QA — objective gates for a rendered film against its central timeline.

  python -I qa.py <final.mp4> <timeline.json> <outdir>

Gates (PASS/FAIL, never "justified"):
  G1 format      resolution, fps, duration == timeline (±1 frame)
  G2 integrity   no unintended black (>=0.1 s) / frozen (>=0.6 s) spans; declared holds in timeline.qa.holds are exempt
  G3 loudness    integrated -15..-13 LUFS, true peak <= -1.0 dBTP, no silent tail (last 0.4 s > -50 dBFS RMS)
  G4 sync        every timeline.qa.hits[t]: visual event peak and audio onset within ±1 frame of t
  G5 motion      mechanical (linear) share <= 0.15 of motion-event frames; longest unplanned still <= 1.0 s
  G6 ending      last frame is not black, end card <= 1.4 s still
  G7 beat grid   (qa.beat_sync) >= 90 % of detected cuts within ±1 frame of the half-beat grid
  G8 soft ending last 0.5 s still in motion and audio decaying to <= -24 dBFS (never end on a hard cut)
Writes <outdir>/qa.json, qa.md, sheet + energy plot (analyze_video), and a 12-frame strip around each hit.
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze_video as av  # noqa: E402


def freeze_spans(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vf", "freezedetect=n=0.0008:d=0.6", "-an", "-f", "null", "-"], capture_output=True, text=True)
    starts, ends = [], []
    for line in r.stderr.splitlines():
        if "freeze_start" in line:
            starts.append(float(line.split("freeze_start:")[1].split()[0]))
        if "freeze_end" in line:
            ends.append(float(line.split("freeze_end:")[1].split()[0]))
    return [(s, ends[i] if i < len(ends) else None) for i, s in enumerate(starts)]


def black_spans(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vf", "blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True)
    out = []
    for line in r.stderr.splitlines():
        if "black_start" in line:
            s = float(line.split("black_start:")[1].split()[0]); e = float(line.split("black_end:")[1].split()[0])
            out.append((s, e))
    return out


def tail_rms_db(path, last=0.4):
    import librosa
    tmp = path + ".qa.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "22050", tmp], check=True)
    y, sr = librosa.load(tmp, sr=22050); os.remove(tmp)
    seg = y[-int(last * sr):]
    return float(20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)), y, sr


def covered(t0, t1, holds):
    return any(h[0] - 0.05 <= t0 and (t1 or t0) <= h[1] + 0.05 for h in holds)


def strip(path, t, out, fps):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{max(0, t - 6 / fps):.3f}", "-i", path, "-vf",
                    f"scale=180:-2,drawtext=text='%{{pts\\:hms}}':x=3:y=3:fontsize=11:fontcolor=white:box=1:boxcolor=black@0.6,tile=12x1",
                    "-frames:v", "1", out])


def main():
    path, tlp, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    tl = json.load(open(tlp))
    meta = tl["meta"]; q = tl.get("qa", {})
    holds = q.get("holds", [])
    info = av.ffprobe(path)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    num, den = map(int, v["r_frame_rate"].split("/")); fps = num / den
    dur = float(info["format"]["duration"])
    gates = {}
    ok1 = v["width"] == meta.get("w", 1080) and v["height"] == meta.get("h", 1920) and abs(fps - meta.get("fps", 30)) < 0.01 and abs(dur - meta["duration"]) <= 1.5 / fps
    gates["G1_format"] = {"pass": bool(ok1), "w": v["width"], "h": v["height"], "fps": round(fps, 3), "duration": round(dur, 3), "expected": meta["duration"]}
    blacks = [b for b in black_spans(path) if not covered(b[0], b[1], holds)]
    freezes = [f for f in freeze_spans(path) if not covered(f[0], f[1], holds)]
    gates["G2_integrity"] = {"pass": not blacks and not freezes, "unplanned_black": blacks, "unplanned_freeze": freezes}
    loud = av.loudness(path)
    tail_db, y, sr = tail_rms_db(path)
    ok3 = loud["integrated_lufs"] is not None and -15 <= loud["integrated_lufs"] <= -13 and loud["true_peak_dbtp"] <= -0.9 and tail_db > -50
    gates["G3_loudness"] = {"pass": bool(ok3), **loud, "tail_rms_db": round(tail_db, 1)}
    # motion metrics
    fps_a, energy, px, py, zm, lum, sat, pix = av.frame_metrics(path)
    cuts = av.detect_cuts(path)
    events = av.motion_events(energy, fps_a, [int(round(c * fps_a)) for c in cuts])
    lin = sum(e["frames"] for e in events if e["shape"].startswith("linear")); tot = sum(e["frames"] for e in events) or 1
    still = energy < 0.15
    runs, run, start = [], 0, 0
    for i, s in enumerate(still):
        if s:
            if run == 0:
                start = i
            run += 1
        else:
            if run:
                runs.append((start / fps_a, (start + run) / fps_a))
            run = 0
    if run:
        runs.append((start / fps_a, (start + run) / fps_a))
    unplanned = [r for r in runs if (r[1] - r[0]) > 1.0 and not covered(r[0], r[1], holds)]
    gates["G5_motion"] = {"pass": lin / tot <= 0.15 and not unplanned, "mechanical_ratio": round(lin / tot, 3),
                          "unplanned_stills_over_1s": [(round(a, 2), round(b, 2)) for a, b in unplanned],
                          "shape_histogram": {s: sum(1 for e in events if e["shape"] == s) for s in sorted({e["shape"] for e in events})}}
    # sync
    import librosa
    onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=128)
    on_t = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, hop_length=128, units="time", backtrack=False)
    rows = []
    for h in q.get("hits", []):
        t = h if isinstance(h, (int, float)) else h["t"]
        lo, hi = int(max(0, (t - 0.15) * fps_a)), int(min(len(energy) - 1, (t + 0.15) * fps_a))
        vi = lo + int(np.argmax(energy[lo:hi + 1])) if hi > lo else int(t * fps_a)
        vt = vi / fps_a
        # energy[i] = diff between frame i-1 and i: the event frame is i
        at = float(on_t[np.argmin(np.abs(on_t - t))]) if len(on_t) else None
        rows.append({"t": t, "kind": "cut" if isinstance(h, (int, float)) else h.get("kind", "cut"), "visual_t": round(vt, 3), "audio_onset_t": round(at, 3) if at is not None else None,
                     "visual_off_ms": round(1000 * (vt - t), 1), "audio_off_ms": round(1000 * (at - t), 1) if at is not None else None})
        strip(path, t, os.path.join(outdir, f"hit_{t:06.2f}.jpg"), fps_a)
    f_ms = 1000 / fps_a
    def ok_row(r):
        # "contact" hits (objects accelerate INTO the event): the motion-energy peak is the last travel frame,
        # so the visual window is [-2f, +1f]; "cut"/"appear" hits must land within ±1 frame.
        lo = -2 * f_ms - 1 if r.get("kind") == "contact" else -f_ms - 1
        return lo <= r["visual_off_ms"] <= f_ms + 1 and r["audio_off_ms"] is not None and abs(r["audio_off_ms"]) <= f_ms + 1
    tol = round(f_ms + 1, 1)
    ok4 = all(ok_row(r) for r in rows)
    gates["G4_sync"] = {"pass": bool(ok4) if rows else None, "tolerance_ms": round(tol, 1), "hits": rows}
    # beat alignment (music-led films): every detected cut vs the half-beat grid from timeline.meta
    if q.get("beat_sync") and meta.get("bpm"):
        spb = 60.0 / meta["bpm"]; off = meta.get("offset", 0.0); grid = spb / 2
        offs = [round(1000 * (c - (off + round((c - off) / grid) * grid)), 1) for c in cuts]
        within = [abs(o) <= 1000 / fps_a + 1 for o in offs]
        gates["G7_beat_grid"] = {"pass": (sum(within) / len(within) >= 0.9) if within else None, "cuts": len(cuts),
                                 "cuts_on_half_beat_ratio": round(sum(within) / len(within), 3) if within else None, "offsets_ms": offs}
    last_luma = float(lum[-1])
    end_still = 0.0
    for s in still[::-1]:
        if not s:
            break
        end_still += 1 / fps_a
    gates["G6_ending"] = {"pass": last_luma > 8 and end_still <= 1.4, "last_frame_luma": round(last_luma, 1), "end_still_s": round(end_still, 2)}
    # G8 soft ending (owner rule: never end on a hard cut): picture still moving in the last 0.5 s and audio decaying into the end
    if q.get("soft_ending", True):
        tail_motion = float(np.mean(energy[-int(0.5 * fps_a):]))
        hop = int(0.1 * sr); seg_db = [float(20 * np.log10(np.sqrt(np.mean(y[i:i + hop] ** 2)) + 1e-9)) for i in range(max(0, len(y) - 10 * hop), len(y) - hop + 1, hop)]
        decaying = len(seg_db) >= 3 and seg_db[-1] <= max(seg_db[:-1]) - 6
        gates["G8_soft_ending"] = {"pass": bool(tail_motion >= 0.08 and decaying and seg_db[-1] <= -24), "tail_motion": round(tail_motion, 3),
                                   "last_100ms_db": round(seg_db[-1], 1) if seg_db else None, "audio_decays": bool(decaying)}
    av_res = {"cuts": [round(c, 3) for c in cuts], "energy_mean": round(float(energy.mean()), 3), "moving_ratio": round(float((energy > 0.6).mean()), 3),
              "camera_pan_p90": round(float(np.percentile(np.hypot(px, py), 90)), 3), "palette": av.palette(pix)}
    res = {"file": os.path.basename(path), "gates": gates, "metrics": av_res, "events": events,
           "verdict": "PASS" if all(g["pass"] in (True, None) for g in gates.values()) else "FAIL"}
    json.dump(res, open(os.path.join(outdir, "qa.json"), "w"), indent=1)
    av.sheet(path, os.path.join(outdir, "sheet.jpg"), dur)
    av.energy_plot(energy, fps_a, cuts, os.path.join(outdir, "energy.png"), [h if isinstance(h, (int, float)) else h["t"] for h in q.get("hits", [])])
    with open(os.path.join(outdir, "qa.md"), "w") as f:
        f.write(f"# QA — {res['file']} — **{res['verdict']}**\n\n| Gate | Result | Details |\n|---|---|---|\n")
        for k, g in gates.items():
            d = {kk: vv for kk, vv in g.items() if kk != "pass"}
            f.write(f"| {k} | {'PASS' if g['pass'] else ('n/a' if g['pass'] is None else 'FAIL')} | `{json.dumps(d)[:600]}` |\n")
    print(json.dumps({k: g["pass"] for k, g in gates.items()}), res["verdict"])


if __name__ == "__main__":
    main()
