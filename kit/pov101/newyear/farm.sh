# resumable: parts of 240 frames, stops taking new parts after 1h45
cd /home/claude/nbr; mkdir -p out; T0=$(date +%s)
work(){ for i in $(seq 0 88); do [ $(( $(date +%s)-T0 )) -gt 6300 ] && return; p=$(printf %03d $i); [ -f out/w$p.mp4 ] && continue; mkdir out/lock$p 2>/dev/null || continue
s=$((i*240)); e=$((s+240)); [ $e -gt 21195 ] && e=21195; node render.mjs nobuild $s $e out/w$p > out/w$p.log 2>&1; rmdir out/lock$p; done; }
rmdir out/lock* 2>/dev/null; for k in $(seq ${1:-2}); do work & sleep 1; done; wait; ls out/w*.mp4 | wc -l
