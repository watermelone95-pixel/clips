# POV 101, newest engine (Dec 31, 2026)
Start new POV 101 videos from this folder. It is the New Year's film: a themed map instead of the pyramid, crisp city and mountains, sudden jumps, varied cameras.
- `build_head.js`: the map. Replace the clock with a landmark that fits the topic; `O` is where each level's stage sits. Scenery (city, mountains) also changes with the topic.
- `build_sets.js`: one set per level. `build.js` = head + sets + tail (look.sh joins them).
- `script.js`: all direction. `at=5` sends a person to level 5's set, `x,y,z@5` in `cam` films there. `buff=2.7 kind=tank logo=BEAST` is the bodybuilder.
- `main.js`: camera director. `SHOT` is the list of angles it rotates through, `LIM` keeps the camera out of walls and tables, `KEEP` lists lines that use their written angle exactly, `TR` is the set of map trips.
- Check every shot: `ST=sa node render.mjs stills auto:0/900/0/1`, then `python3 sheet.py sa 0 200 s.jpg`.
- Narrator is Knox (see ../SKILL.md). Skies and `tx/` come from `../kit` and `mktex.py`.

## For vertical daily Shorts, start from `../daily/floor-is-lava/` (Jan 1, 2027)
Same engine, already set to 1080x1920 and 30 fps, every shot written by hand. Mistakes met while making it:
- Cutting Knox too tight clips word ends ("market" became "mark"). Look for the quiet spot after the word, then transcribe the voice alone before building anything.
- A rising or falling sea can cover the camera or the next set: check the height of both at every cut.
- A level's first pose must already be in place while the camera flies in, or he stands sunk in the furniture.
- Words that pop on screen must end before the next cut, or they land on a face. Keep faces above the captions (aim the camera at the chest, not the head).
- A huge wall behind a set (headboard, bookcase) hides the world. Leave a gap to the sky.
- The `concrete` texture looks dirty on white things; use `marble` or a plain material.
- The very first frame should already show the crazy thing, not a close-up of him.
