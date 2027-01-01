# Watch the Hands (TikTok @watch_the_hands): the locked style
Locked by the user on 2026-12-31 after "The Perfect Pair" sunset video ("That perfect lock in that animation for watch the hands"). It replaces the glove/manga look from "In The Pool", kept in `old-style-1/` only as an archive.
Reference frames: look-1.jpg, look-2.jpg.

**Stays the same every time**
- 1080x1920, 30 fps. Neon tiles fall flat onto a 3D-looking piano: left hand blue, right hand red, note letter on each tile. White lightning line along the top of the keys, sparks and key glow on every hit.
- Two real 3D human hands (skin, knuckles, tendons, nails; `hands/`) in hoodie sleeves: LEFT BLUE, RIGHT RED. Fingers bend at the joints, the wrist turns, the arm slides to the next notes, idle fingers stay relaxed. Zoomed out, about 26 white keys wide.
- Background: sunset above a sea of clouds (sky.py), with a blue and a red paper plane.
- SOUND ON / WAIT FOR THE DROP, then 3-2-1 on the beat into the neon song title; ends with THANKS FOR LISTENING / PICK THE NEXT SONG / comment it! Length 1:30.

**Changes with each song:** the notes, the sound, the title and the timings. Change the background only if he asks. Original art only, no copied characters.

**How to make one**
1. Notes: `song.json` = {"notes":[{"t":seconds,"d":length,"p":midi note}]}. From a Falling Note zip read MIDI/Song.mid (channel 0 = right hand, 1 = left). From a Falling Note VIDEO: `ext.py` then `notes.py` (both were tuned by hand to the Perfect Pair clip; check against the sound).
2. plan.py: set DUR, CYC (times of the bar starts in the song) and, if needed, the right/left split (p>=64). render.py: HIT, END and the words in title(). audio.py: fixed times, then `python3 audio.py` -> mix.wav (1 s of lead-in).
3. `pip install skia-python scipy numpy`; Chrome at /usr/bin/google-chrome.
4. Look first: `python3 plan.py; python3 hands/dump.py; cd hands; npm i; node plan.mjs; node check.mjs; node farm.mjs 330 331; cd ..; python3 render.py still 11`. Want: spikes 0, nearly no "miss at hit" (Perfect Pair: 5 of 493).
5. `nohup bash make.sh out-name &` (about 35 minutes for 1:30), then check frames, length and sync.
6. Posting: Windsor tiktok_organic account _000ZdFMoAjyBMnHOthz5nwl4_QzxYwNlGlJ; host the mp4 on the `watchhands` branch (under 100 MB). No AI label (his standing rule).

**Learned on the way**
- He rejected: a full real-3D cozy room, flat drawn hands, long splayed fingers, colored gloves/hands. Keep these hands.
- Look for: skin poking out of the sleeve, thumbs overlapping while one hand rests, the first note missing its key.
- Hand model: hands/right.glb from @webxr-input-profiles/assets (MIT, see the licence file).
