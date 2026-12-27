# run once per new machine: gets the narrator voice (Kokoro v0.19, Apache 2.0) and the Python packages
set -e; cd "$(dirname "$(readlink -f "$0")")"
python3 -c "import onnxruntime,soundfile,piper" 2>/dev/null || pip install --break-system-packages -q onnxruntime soundfile piper-tts numpy
[ -f voice/kokoro-en-v0_19/model.onnx ] || { mkdir -p voice; curl -fsSL -o voice/k.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-en-v0_19.tar.bz2; tar xjf voice/k.tar.bz2 -C voice; rm voice/k.tar.bz2; }
fc-list | grep -qi "Inter" || echo "WARNING: the Inter font is missing, captions will look different"
which ffmpeg node; echo ready
