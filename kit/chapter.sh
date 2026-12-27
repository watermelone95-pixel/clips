# usage: bash chapter.sh NAME  - renders one widescreen chapter, then shrinks it so 10 chapters fit in one file under 100 MB
set -e; cd "$(dirname "$(readlink -f "$0")")"; bash go.sh $1 big_$1; mkdir -p chapters
for p in 1 2; do o="-an -f null /dev/null"; [ $p = 2 ] && o="-c:a aac -b:a 128k -ar 48000 -movflags +faststart chapters/tmp_$1.mp4"; ffmpeg -v error -y -i done/big_$1.mp4 -c:v libx264 -preset slow -b:v 720k -maxrate 3M -bufsize 6M -pix_fmt yuv420p -r 30 -pass $p -passlogfile f_$1/out/pass $o; done
mv chapters/tmp_$1.mp4 chapters/$1.mp4; rm done/big_$1.mp4; ls -l chapters/$1.mp4
