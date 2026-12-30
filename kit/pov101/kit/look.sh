#!/bin/bash
# bash look.sh 1.2,6,14.4 sheet.jpg 460 4 : stills at those seconds, tiled
cd "$(dirname "$0")"; rm -rf st; node render.mjs stills $1 > look.log 2>&1; grep -vE " [0-9]+ms$" look.log | cut -c1-500 | sort -u | head -30; cd st && N=$(ls *.jpg|wc -l) && C=${4:-4} && ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=${3:-460}:-1,tile=${C}x$(((N+C-1)/C))" -frames:v 1 ../$2
