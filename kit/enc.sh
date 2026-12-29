#!/bin/bash
# enc.sh V N kbps : encodes chapters LV_00..N to AV1 as they become ready
cd /home/claude/clips/kit; mkdir -p enc$1
for i in $(seq -f %02g 0 $2); do n=L$1_$i; until grep -q "^done $n" /tmp/rq.log; do sleep 10; done
[ -f enc$1/$n.mp4 ] || { nice -n 5 ffmpeg -v error -y -i chapters/$n.mkv -an -c:v libsvtav1 -preset 6 -b:v ${3}k -g 150 -pix_fmt yuv420p enc$1/t.mp4 >/dev/null 2>&1 && mv enc$1/t.mp4 enc$1/$n.mp4; echo "$n $(ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 enc$1/$n.mp4) $(date +%H:%M)" >> /tmp/enc.log; }; done; echo "ALL $1" >> /tmp/enc.log
