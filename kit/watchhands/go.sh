cd "$(dirname "$0")"; for i in "$@"; do [ -s p$i.mp4 ] || python3 render.py seg $((i*325)) $((i*325+325)) p$i.mp4; done
