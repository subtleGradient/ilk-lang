#!/bin/sh
# sheet.sh OUT COLS WIDTH IMG... : contact sheet with ffmpeg
out=$1 cols=$2 w=$3; shift 3
t=$(mktemp -d); i=0
for f; do ln -s "$(realpath "$f")" "$t/$(printf %04d $i).png"; i=$((i+1)); done
ffmpeg -v error -y -framerate 1 -i "$t/%04d.png" -vf "scale=$w:-2,tile=${cols}x$(((i+cols-1)/cols)):padding=6:margin=6:color=0x222222" -frames:v 1 "$out"; rm -r "$t"
