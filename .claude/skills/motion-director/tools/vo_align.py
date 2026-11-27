#!/usr/bin/env python3
"""Word timings for narration takes (local faster-whisper, no API cost) -> words.json, then script-exact captions.

  python -I vo_align.py <dir_with_mp3s>                      # writes <dir>/words.json
  python -I vo_align.py --captions <words.json> <take.mp3> <offset_s> "<exact script>" > captions.json
Whisper gives the timing; the on-screen words come from the SCRIPT (Whisper mishears brand names: "ClipeiAKI" -> "Clipei a Kai").
Brand pairs like "Clipei aqui" are merged into one caption word ("ClipeiAKI").
"""
import glob, json, os, sys


def align(d):
    import librosa
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    out = {}
    for f in sorted(glob.glob(os.path.join(d, "*.mp3")) + glob.glob(os.path.join(d, "*.wav"))):
        a, _ = librosa.load(f, sr=16000, mono=True)  # decode ourselves (PyAV/faster-whisper version skew)
        segs, _ = m.transcribe(a, language="pt", word_timestamps=True, vad_filter=False)
        out[os.path.basename(f)] = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
        print(os.path.basename(f), " ".join(x["w"] for x in out[os.path.basename(f)]))
    json.dump(out, open(os.path.join(d, "words.json"), "w"), ensure_ascii=False, indent=1)


def captions(words_json, take, off, script, brand=("clipei", "aqui", "ClipeiAKI")):
    W = json.load(open(words_json))[take]
    caps = [{"w": w["w"], "s": round(w["s"] + off, 3), "e": round(w["e"] + off, 3)} for w in W]
    for i, c in enumerate(caps):
        if c["w"].lower().startswith(brand[0]) and i + 1 < len(caps) and caps[i + 1]["w"].lower().startswith(brand[1]):
            c["e"] = caps[i + 1]["e"]; caps[i + 1]["w"] = ""
    caps = [c for c in caps if c["w"]]
    toks = script.split()
    if len(toks) != len(caps):
        sys.exit(f"token mismatch: script {len(toks)} vs audio {len(caps)} — check the take or the script")
    for c, t in zip(caps, toks):
        c["w"] = t
    return caps


if __name__ == "__main__":
    if sys.argv[1] == "--captions":
        print(json.dumps(captions(sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5]), ensure_ascii=False, indent=1))
    else:
        align(sys.argv[1])
