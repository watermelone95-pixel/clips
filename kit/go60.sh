# Never edit this file while it runs (bash reads it as it goes, the end of the run then fails).
# usage: go60.sh name output-name [chunk chunk ...]  (chunks = first frames of the 240-frame parts to render again, after a build)
#   (v3 films: any frame rate, sound from parts/NAME.sound.py -> out/mix.wav)
set -e; cd "$(dirname "$(readlink -f "$0")")"; mkdir -p done; [ -f f_$1/out/mix.wav ]; cd f_$1; O=../done/$2; RE=" ${*:3} "; [ $# -gt 2 ] || rm -f part*.mp4; node song.js; read N FPS D <<< $(node -p "const s=require('./score');[Math.round(s.DURATION*s.FPS),s.FPS,s.DURATION].join(' ')"); : > out/list.txt; : > out/r.log
for ((a=0;a<N;a+=240)); do b=$((a+240)); ((b>N)) && b=$N; ok=; if [ -f part$a.mp4 ] && [[ $RE != *" $a "* ]]; then echo "file '../part$a.mp4'" >> out/list.txt; continue; fi; for try in 1 2 3; do F0=$a F1=$b timeout -k 5 1500 node engine/render.js video >>out/r.log 2>&1 && ok=1 && break; done; [ $ok ]; cp out/video.mp4 part$a.mp4; echo "file '../part$a.mp4'" >> out/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -c copy out/full.mp4
ffmpeg -v error -y -i out/full.mp4 -i out/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 256k -ar 48000 -t $D $O.mp4
ffmpeg -v error -y -i $O.mp4 -vf "fps=2,scale=225:-1,tile=12x10" -frames:v 1 -update 1 -q:v 3 out/final.jpg
echo "$2 $(ffprobe -v error -show_entries stream=duration,nb_frames,r_frame_rate -of csv=p=0 $O.mp4 | tr '\n' ' ')"; ffmpeg -hide_banner -i $O.mp4 -vf blackdetect=d=0.2,freezedetect=n=0.0003:d=0.5 -af silencedetect=n=-45dB:d=0.5,volumedetect -f null - 2>&1 | grep -E "black_start|freeze_|silence_|mean_vol|max_vol" || true
