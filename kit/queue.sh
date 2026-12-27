#!/bin/bash
# usage: put one chapter name per line in /tmp/queue (END to stop), then: nohup bash queue.sh &   Renders them one by one and pushes every finished chapter to the long branch. Log: /tmp/rq.log
cd "$(dirname "$(readlink -f "$0")")"; # continuing an unfinished video in a new session: first clone its finished chapters from the long branch into /tmp/long and chapters/
 mkdir -p /tmp/long chapters; echo "waiting for first" > /tmp/rq.log
push() { cp chapters/$1.mp4 /tmp/long/; (cd /tmp/long && rm -rf .git && git init -q -b long && git config user.name Claude && git config user.email noreply@anthropic.com && git add -A && git commit -qm "Chapters so far" && for i in 1 2 3; do git push -qf https://github.com/watermelone95-pixel/clips long && echo "pushed $1" && break; sleep 10; done); }
n=1
while true; do l=$(sed -n ${n}p /tmp/queue 2>/dev/null); if [ -z "$l" ]; then sleep 10; continue; fi; [ "$l" = END ] && break
echo "start $l $(date +%H:%M)" >> /tmp/rq.log; if bash chapter.sh $l > /tmp/r_$l.log 2>&1; then echo "done $l $(date +%H:%M)" >> /tmp/rq.log; push $l >> /tmp/rq.log 2>&1; else echo "FAILED $l" >> /tmp/rq.log; fi; n=$((n+1)); done; echo ALLDONE >> /tmp/rq.log
