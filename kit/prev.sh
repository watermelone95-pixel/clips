# usage: bash prev.sh NAME seconds seconds ...  -> f_NAME/out/check.png (up to 18 frames)
cd "$(dirname "$(readlink -f "$0")")/f_$1"; shift; node song.js 2>&1 | grep -i error; rm -rf out/stills; timeout 170 node engine/render.js stills $@ 2>&1 | grep -iE "error|undefined"; ffmpeg -v error -y -pattern_type glob -i 'out/stills/*.png' -vf scale=300:-1,tile=6x3 -frames:v 1 -update 1 out/check.png
