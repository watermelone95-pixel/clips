# in the Higgsfield XL sandbox: bash rfarm.sh OUTDIR FRAMES PART WORKERS ; keeps finished parts, safe to run again
O=$1;N=$2;Z=$3;J=$4;mkdir -p $O /tmp/w;cd /tmp/w
[ -f /tmp/chromium ] || (cd ~/r && node --input-type=module -e "import c from '@sparticuz/chromium';await c.executablePath()")
rm -rf cop;tar xzf ~/r/cop.tgz;cd cop;npm i >/dev/null 2>&1;[ -f ~/r/timing.json ]&&cp ~/r/timing.json .
npx esbuild entry.js --bundle --splitting --format=esm --outdir=dist --log-level=error;export CH=/tmp/chromium
P=$(((N+Z-1)/Z));seq 0 $((P-1))|xargs -P $J -I{} bash -c 'i={};[ -f '$O'/w$i.mp4 ]&&exit 0;s=$((i*'$Z'));e=$((s+'$Z'));[ $e -gt '$N' ]&&e='$N';mkdir -p /tmp/d$i;cp -rs $PWD/. /tmp/d$i/ 2>/dev/null;cd /tmp/d$i;rm -f index.html;node render.mjs nobuild $s $e /tmp/w$i >/tmp/w$i.log 2>&1;[ -f /tmp/w$i.mp4 ]&&cp /tmp/w$i.mp4 '$O'/w$i.part&&mv '$O'/w$i.part '$O'/w$i.mp4;rm -rf /tmp/d$i'
ls $O/*.mp4|wc -l
