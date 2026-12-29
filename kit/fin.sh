#!/bin/bash
# fin.sh V LASTINDEX OUT : join encoded chapters + one audio track, then checks
set -e; cd /home/claude/clips/kit; : > enc$1/v.txt; : > enc$1/a.txt; t=0
for i in $(seq -f %02g 0 $2); do n=L$1_$i; echo "file '$n.mp4'" >> enc$1/v.txt
f=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 enc$1/$n.mp4); s=$((f*1600)); ffmpeg -v error -y -i chapters/$n.mkv -vn -af "aresample=48000,apad,atrim=end_sample=$s" -ac 2 -c:a pcm_s16le enc$1/$n.wav; echo "file '$n.wav'" >> enc$1/a.txt
python3 -c "t=$t/30; print('$n', '%d:%02d'%(t//60,t%60), round(t,2))"; t=$((t+f)); done
ffmpeg -v error -y -f concat -safe 0 -i enc$1/a.txt -c:a aac -b:a 192k enc$1/audio.m4a
ffmpeg -v error -y -f concat -safe 0 -i enc$1/v.txt -i enc$1/audio.m4a -map 0:v -map 1:a -c copy -movflags +faststart done/$3.mp4; rm enc$1/*.wav
ffprobe -v error -show_entries format=duration,size:stream=codec_name,duration,width,height,r_frame_rate -of csv=p=0 done/$3.mp4
ffmpeg -hide_banner -i done/$3.mp4 -vf scale=320:-1,blackdetect=d=0.4,freezedetect=n=0.0005:d=1 -af silencedetect=n=-45dB:d=1.2,volumedetect -f null - 2>&1 | grep -E "black_start|freeze_start|silence_start|mean_vol|max_vol" || true
