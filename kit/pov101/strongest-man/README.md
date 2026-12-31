# POV 101: "Trained by the Strongest Man Alive" (Dec 31, 2026)
Working code of a finished 2:30 POV 101 Short with Knox's voice. For the newest look (themed map, sharp city and mountains, jumps, varied cameras) start from `../newyear/`. Use this folder for what worked in a Short:
- Flying: `F4`, `T6`, `Y6` are paths through the big world and keys with level `-4` follow the star.
- `BEAMS`: lasers and ice breath from a mouth. `draw.js`: `buff:1` is the short, super buff body, `ice` a frozen block, `soot` a burnt face, `band` a headband.
- Far islands, floating rocks, balloons, boats and mountains are at the top of the sets in `build.js`.
## Voice and final mix (nothing to ask the user for)
1. Knox is made with Higgsfield `generate_audio`. Files from Higgsfield cannot be downloaded to the workspace, so do voice work in its `sandbox_exec`: faster-whisper word times, cut into phrases, lay out with pauses, write `voice.wav` and `timing.json`. Read the small `timing.json` back as text.
2. `sound.py` here writes `bed.wav`: music and effects only, already dipped under the words in `timing.json`.
3. Push the picture (H.264, about 4.7 Mbit/s) and the bed (flac) to `work/` on the `pov101` branch. In the sandbox, curl both from raw.githubusercontent.com and mix: voice at about -19 dB times 1.25 plus bed times 0.85, soft limit. About -14.6 LUFS. Transcribe the mix to check every word is clear.
4. `media_upload`, PUT from the sandbox, `media_confirm`. The returned link plays for the user and works as `video_url` in Windsor. Keep it under 95 MB.
## Mistakes already made
- A floating island or balloon between the camera and the map: check the map shot of every flight.
- The camera flying through the map after a level that faces the sea: go out sideways first.
- Motion blur on a flying star: set `mb` to 0 there.
- Two people too far apart for the narrow frame: at 9:16 the picture is about 0.53 x distance wide with a 50 degree lens.
- A wrong word number in `w('line', n)` stops the page from loading. `w` now names the bad one.
