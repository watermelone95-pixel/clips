#!/bin/bash
# bash farm.sh TOTAL_FRAMES : two queues of 90-frame parts, safe to run again after a stop
cd "$(dirname "$0")"; N=${1:-2795}; Z=90; P=$(( (N+Z-1)/Z )); mkdir -p out; npx esbuild entry.js --bundle --splitting --format=esm --outdir=dist --log-level=error
q(){ for ((i=$1;i<P;i+=2)); do s=$((i*Z)); e=$((s+Z)); [ $e -gt $N ] && e=$N; for k in 1 2; do [ -f out/w$i.mp4 ] || node render.mjs nobuild $s $e out/w$i > out/w$i.log 2>&1; done; done; }
q 0 & q 1 & wait; for ((i=0;i<P;i++)); do echo "file 'out/w$i.mp4'"; done > l.txt
