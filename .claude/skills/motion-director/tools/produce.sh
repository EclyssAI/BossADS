#!/usr/bin/env bash
# Full pipeline for one production folder: picture -> score/SFX -> mux -> QA.
#   produce.sh <root_dir> <production_rel_dir> [--draft] [--webgl] [--sub N] [--jobs N] [--audio]
#   --audio: keep the existing out/picture.mp4 and redo only score/mix -> mux -> QA
# <production>/index.html (seek(t) page) + <production>/timeline.json (central timeline) are required.
# Outputs <production>/out/{picture.mp4,mix.wav,final.mp4,qa/*}
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$1" && pwd)"; PROD="$2"; shift 2
SUB=6; JOBS=3; SCALE=1; EXTRA=(); AUDIO_ONLY=0; BOOSTQA=1
while [ $# -gt 0 ]; do case "$1" in
  --draft) SUB=1; SCALE=0.5;;
  --webgl) EXTRA+=(--webgl);;
  --sub) SUB="$2"; shift;;
  --jobs) JOBS="$2"; shift;;
  --audio) AUDIO_ONLY=1;;
  --no-boost) BOOSTQA=0;;
esac; shift; done
PY="${MD_PYTHON:-python3}"
D="$ROOT/$PROD"; OUT="$D/out"; mkdir -p "$OUT"
TL="$D/timeline.json"
read -r W H FPS DUR < <("$PY" -I -c "import json,sys; m=json.load(open(sys.argv[1]))['meta']; print(m.get('w',1080), m.get('h',1920), m.get('fps',30), m['duration'])" "$TL")
BOOST=""
# fast moves measured by the previous QA run (event peak energy >= 12) get 32 distinct subframes (see render.mjs --boost)
if [ "$BOOSTQA" = 1 ] && [ "$SUB" -gt 1 ] && [ -f "$OUT/qa/qa.json" ]; then BOOST=$("$PY" -I -c "import json,sys; e=json.load(open(sys.argv[1])).get('events',[]); print(','.join(f'{max(0,x[\"t0\"]-0.1):.2f}-{x[\"t1\"]+0.1:.2f}' for x in e if x.get('peak_energy',0)>=12))" "$OUT/qa/qa.json"); fi
[ -n "$BOOST" ] && EXTRA+=(--boost "$BOOST" --boost-sub 32) && SUB=$([ "$SUB" -ge 8 ] && echo 8 || echo 4) && echo "boost: $BOOST"
[ "$AUDIO_ONLY" = 1 ] && [ -f "$OUT/picture.mp4" ] || node "$HERE/render.mjs" --root "$ROOT" --page "$PROD/index.html" --out "$OUT/picture.mp4" --w "$W" --h "$H" --fps "$FPS" --dur "$DUR" --sub "$SUB" --jobs "$JOBS" --scale "$SCALE" "${EXTRA[@]}"
"$PY" -I "$HERE/audio_engine.py" "$TL" "$OUT/mix.wav"
ffmpeg -nostdin -v error -y -i "$OUT/picture.mp4" -i "$OUT/mix.wav" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -t "$DUR" -movflags +faststart "$OUT/final.mp4"  # picture.mp4 = CRF12 master (not versioned)
"$PY" -I "$HERE/qa.py" "$OUT/final.mp4" "$TL" "$OUT/qa"
echo "final -> $OUT/final.mp4"
