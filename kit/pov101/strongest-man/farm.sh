#!/bin/bash
# bash farm.sh TOTAL_FRAMES : three queues of 270-frame parts, safe to run again after a stop
cd "$(dirname "$0")"; N=${1:-2700}; P=$(( (N+269)/270 )); npx esbuild entry.js --bundle --splitting --format=esm --outdir=dist --log-level=error
q(){ for ((i=$1;i<P;i+=3)); do s=$((i*270)); e=$((s+270)); [ $e -gt $N ] && e=$N; for k in 1 2; do [ -f w$i.mp4 ] || node render.mjs nobuild $s $e w$i > w$i.log 2>&1; done; done; }
q 0 & q 1 & q 2 & wait
for ((i=0;i<P;i++)); do echo "file 'w$i.mp4'"; done > l.txt
