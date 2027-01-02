cd /home/claude/v3
while pgrep -f "farm.sh 2 0 1 2 3" >/dev/null; do sleep 5; done
pkill -f "render.mjs nobuild"; sleep 2; rm -f out/*.tmp.mp4
for k in 1 2 3; do bash farm.sh 2 $(seq 88 -1 0); done
echo ALLDONE
