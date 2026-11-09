#!/usr/bin/env bash
# Join clips/01.mp4 ... 06.mp4 into out/walkthrough_30s.mp4 (1080x1920, 30 fps).
# Shots share keyframes, so hard cuts are seamless. FADE=0.2 gives short dissolves
# but each fade overlaps two clips, so the total becomes 30 - 5*FADE seconds.
# Usage: ./assemble.sh [music.mp3]
set -euo pipefail
cd "$(dirname "$0")"

MUSIC="${1:-}"
FADE="${FADE:-0}"           # seconds of crossfade between shots (0 = hard cut)
W=1080; H=1920; FPS=30      # use W=1920 H=1080 for 16:9
OUT="out/walkthrough_30s.mp4"

clips=(clips/0[1-6].mp4)
[ "${#clips[@]}" -eq 6 ] && [ -f "${clips[0]}" ] || { echo "Need clips/01.mp4 ... 06.mp4" >&2; exit 1; }
mkdir -p out

inputs=(); filt=""
for i in "${!clips[@]}"; do
  inputs+=(-i "${clips[$i]}")
  filt+="[$i:v]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},setsar=1,format=yuv420p[v$i];"
done

if [ "$FADE" = "0" ]; then
  filt+="[v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0[vout]"
else
  prev="v0"; offset=0
  for i in 1 2 3 4 5; do
    d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "${clips[$((i-1))]}")
    offset=$(awk -v o="$offset" -v d="$d" -v f="$FADE" 'BEGIN{printf "%.3f", o+d-f}')
    filt+="[$prev][v$i]xfade=transition=fade:duration=${FADE}:offset=${offset}[x$i];"
    prev="x$i"
  done
  filt="${filt%;}"; filt="${filt%\[x5\]}[vout]"
fi

if [ -n "$MUSIC" ]; then
  ffmpeg -y "${inputs[@]}" -i "$MUSIC" -filter_complex "$filt" \
    -map "[vout]" -map 6:a -af "afade=t=out:st=28:d=2" -shortest \
    -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -y "${inputs[@]}" -filter_complex "$filt" -map "[vout]" \
    -c:v libx264 -crf 18 -preset slow -movflags +faststart "$OUT"
fi
echo "Wrote $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")s)"
