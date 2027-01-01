# POV 101 daily: "Your Life If the Floor Was Really Lava" (Jan 1, 2027)
Working code of a finished 1:33 vertical Short, 1080x1920, 30 fps. **The newest engine set up for a vertical Short: start the next daily from a copy of this folder.**
Setup: `npm i`, `python3 mktex.py` (with `mkdir raw`), copy `../../kit/sky_*.jpg` here, `pip install soundfile scipy pillow`.
- `world_lava.js` the map and scenery, `sets.js` the six sets, `script.js` all direction, `mkmain.py` the camera, light, effects and moving parts (it also reuses lines of `main_old.js`). `bash b.sh` joins them into `build.js` and `main.js`.
- `bash look.sh DIR 1.2,6,14.4` makes `DIR.png`, a sheet of small test pictures (`IK=.35` is quickest, about half a second each). `bash farm.sh FRAMES` renders in 90-frame parts: 45 to 60 minutes for 93 seconds on 2 cores.
- To fix a few seconds: delete only those `out/wN.mp4` parts, copy the new files in, run `farm.sh` again.
- Jumps: `hop=x,z,seconds,arc,y`. `@0` films the whole map, `@3` films at set 3.
- `F`, `pt`, `flush` and the `f...` builders in `world_lava.js` make giant furniture; `lava()` in `core.js` is the lava, and its cooling ring turns it into carpet.
- Voice: `voice_lay.py` runs in the Higgsfield sandbox (word times from faster-whisper in `a.json`). `putwork.sh FILE NAME` puts one file in `work/` on the `pov101` branch for the sandbox to fetch.
