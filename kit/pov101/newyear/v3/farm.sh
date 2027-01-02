# farm.sh workers parts... ; resumable
cd /home/claude/v3; N=$1; shift; rm -rf out/*.lock; 
work(){ for i in "$@"; do p=$(printf %03d $i); [ -s out/w$p.mp4 ] && continue; mkdir out/$p.lock 2>/dev/null || continue; s=$((i*240)); e=$((s+240)); [ $e -gt 21195 ] && e=21195; for k in 1 2 3; do node render.mjs nobuild $s $e out/w$p > out/w$p.log 2>&1; [ -s out/w$p.mp4 ] && break; done; rmdir out/$p.lock; done; }
for n in $(seq $N); do (sleep $((n*4)); work "$@") & done; wait; ls out/w???.mp4 | wc -l
