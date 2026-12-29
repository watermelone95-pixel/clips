#!/bin/bash
# usage: like queue.sh, for 3D long videos (v2 looks): one chapter name per line in /tmp/queue, END to stop. Renders with go8.sh, keeps chapters/NAME.mkv here and pushes a small-loss copy (NAME.mp4) to the long branch. Log /tmp/rq.log
cd "$(dirname "$(readlink -f "$0")")"; mkdir -p /tmp/long chapters; echo start > /tmp/rq.log; n=1
while true; do l=$(sed -n ${n}p /tmp/queue 2>/dev/null); if [ -z "$l" ]; then sleep 10; continue; fi; [ "$l" = END ] && break
echo "start $l $(date +%H:%M)" >> /tmp/rq.log; if bash go8.sh $l > /tmp/r_$l.log 2>&1; then echo "done $l $(date +%H:%M) $(tail -1 /tmp/r_$l.log)" >> /tmp/rq.log
ffmpeg -v error -y -i chapters/$l.mkv -c:v libx264 -preset veryfast -crf 18 -maxrate 8M -bufsize 16M -c:a aac -b:a 256k /tmp/long/$l.mp4; (cd /tmp/long && rm -rf .git && git init -q -b long && git config user.name Claude && git config user.email noreply@anthropic.com && git add -A && git commit -qm "Chapters so far" && for i in 1 2 3; do git push -qf https://github.com/watermelone95-pixel/clips long && echo "pushed $l" && break; sleep 10; done) >> /tmp/rq.log 2>&1
else echo "FAILED $l" >> /tmp/rq.log; fi; n=$((n+1)); done; echo ALLDONE >> /tmp/rq.log
