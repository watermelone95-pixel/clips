---
name: pov-101-video
description: Makes POV 101 videos and Shorts in the channel's permanent look. Use for any "make a vid" or "make a short" for POV 101, "Your Life as a..." level stories, or "the pyramid animation".
---

# POV 101 video

The channel's permanent animation, set by the user on 2026-12-30 with "Your Life as a Faceless AI Creator". `kit/` is that finished film as working code: change the story, people and places, and keep the look and the camera.

## What always stays

- 2D characters with thick ink outlines and stick limbs, in a real 3D world. Never 3D or realistic people.
- "You" is the star. Tell it as "Your Life as a ...", in six levels climbing a pyramid, each level named and explained, with a joke in each and a twist at the end.
- **No cuts.** Between levels the camera pulls very far out, shows the whole map with numbered pins and the YOU marker, then flies down into the next level. Inside a level it glides.
- Mirror passes for water, mirrors, ice and wet or polished floors. Ray-traced paint, chrome and gold. Ray-marched light beams.
- Textured, displaced surfaces. Rain, snow or dust in the air, chosen for each level, and a dust or splash burst when something stops.
- Every level has its own time of day, weather and color grade.
- Big Bangers titles, short bold captions, narrator voice Knox, always (Higgsfield preset voice `195e386a-cb61-5c1b-a53b-0e2f0669c408`, model auto, use_case voiceover; the user chose him on 2026-12-31 and disliked the old Kokoro voice), music that adds a layer per level and goes silent before the punchlines.
- Shorts are vertical and 1:30. No thumbnail for Shorts. Hook in the first 5 seconds. Compare against `kit/ref-approved.jpg` before sending.

"You" is always the paper bag man; only his outfit changes to fit the story (confirmed by the user). New story, sets and supporting people each time. Change anything else only when the user asks. Original characters only. Keep violence cartoonish.

## Steps

1. Script: about 230 words for 1:30, hook in the first 3 seconds, one event every 2 to 4 seconds. Check any real facts.
2. Copy `kit/` to a work folder and do Setup. Put the lines in `voice.py`: ids `l1` to `l6` are the level titles, with about 2.4 seconds of silence before each for the flight. Run it, then `hear.py voice.wav`.
3. Textures: `mktex.py` writes generated ones. Any photo saved as `raw/<name>.png` replaces the generated one of that name, so make photos with Higgsfield (model auto, about 0.75 credits each, at most 4 at once) if they can be downloaded.
4. World: `build.js`. `S` and `Y` are the pyramid's step sizes and heights, `O` is where each set stands. One block per level.
5. Film: `main.js`.
   - `LK`, `TRK`: light and grade for each time of day, and when each is used.
   - `K`: camera keys as [time, level, target xyz, angle round, angle up, distance, lens, roll]. `map()` keys are the far views.
   - `win(A(...))`: people and their timed poses. `w('line', n)` is the time of a word.
   - `LTS`: lamps and beams. `RTS`: what ray-traced paint can see. `MIR`: the mirror plane for each level. All three must match the new set.
   - `DUR`: total length. `AR`, `DP` and `TRK` use line ids, so rename them together.
6. Look: `bash look.sh 1.2,6,14.4 sheet.jpg`. This also writes `ev.json`, which `sound.py` needs. Check every level at three times or more. Usual faults: a prop over a face, the star drifting out of the narrow frame, a set lower than the pyramid step it stands on, too much haze, pops over faces.
7. Sound: edit the moments in `sound.py`, run it, then `hear.py mix.wav`.
8. Render: `bash farm.sh FRAMES` in the background. About 2 hours for 1:30 on 2 CPU cores, so tell the user first. A 10 to 15 minute video takes roughly 13 to 20 hours: say so and agree a plan before starting.
9. Join `l.txt` with `mix.wav` using ffmpeg (crf 20, `volume=2dB,alimiter=limit=0.89:level=false`), check a one-per-second sheet, fix bad seconds by rendering only those, then send.

## Setup

- `npm i`
- `pip install kokoro-onnx sherpa-onnx soundfile scipy pillow`
- Into `dl/`: `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the thewh1teagle/kokoro-onnx GitHub releases (`model-files-v1.0`), and `sherpa-onnx-whisper-base.en` from the k2-fsa/sherpa-onnx releases (`asr-models`), unpacked in `dl/asr/`.
- `render.mjs` expects Chrome at `/usr/bin/google-chrome`.

Never post without the user's go-ahead. Say plainly that ray tracing covers paint and metal, while mirrors and water use a second render of the scene.
