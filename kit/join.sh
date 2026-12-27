# usage: bash join.sh OUT chapter1 chapter2 ...  - joins finished chapters into done/OUT.mp4 and checks length and size
set -e; cd "$(dirname "$(readlink -f "$0")")"; o=$1; shift; : > chapters/list.txt; for c in "$@"; do echo "file '$c.mp4'" >> chapters/list.txt; done
mkdir -p done; ffmpeg -v error -y -f concat -safe 0 -i chapters/list.txt -c copy -movflags +faststart done/$o.mp4
s=$(stat -c %s done/$o.mp4); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 done/$o.mp4); echo "$o: $d seconds, $((s/1000000)) MB"
[ $s -lt 97000000 ] || { echo "TOO BIG: must be under 97 MB"; exit 1; }; python3 -c "import sys; d=float('$d'); sys.exit(0 if d<897 else 'TOO LONG: YouTube refuses more than 15:00 on channels that are not phone-verified')"
