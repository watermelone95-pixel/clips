#!/bin/bash
# Whole video from song.json + mix.wav. About 35 minutes for 1:30 on 2 cores. Usage: bash make.sh out-name   (run it in the background)
set -e; cd "$(dirname "$0")"; rm -rf hands/out p*.mp4
python3 plan.py; python3 hands/dump.py
cd hands; [ -d node_modules ] || npm i --silent; node plan.mjs; node check.mjs
n=$(python3 -c "import json;print(len(json.load(open('frames.json'))))"); node farm.mjs 0 $((n/2)) & a=$!; node farm.mjs $((n/2)) $n; wait $a; cd ..
s=$(((n+5)/6)); part(){ for i in "$@"; do e=$((i*s+s)); python3 render.py seg $((i*s)) $((e<n?e:n)) p$i.mp4; done; }
part 0 2 4 & a=$!; part 1 3 5; wait $a; for i in 0 1 2 3 4 5; do echo "file p$i.mp4"; done > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 22M -pix_fmt yuv420p -c:a aac -b:a 256k -t $(python3 -c "print($n/30)") -movflags +faststart "$1.mp4"; echo ALLDONE
