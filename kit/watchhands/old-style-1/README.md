# Watch the Hands (TikTok @watch_the_hands): the locked style
The user locked this look on 2026-12-31 after the "In The Pool" piano edit ("that's perfect"). Use it for every Watch the Hands video.
Reference frames: look-1.jpg, look-2.jpg.

**Stays the same every time**
- 1080x1920, 30 fps. Tiles fall in perspective onto the piano: left hand orange, right hand red, note letter on each tile.
- A moving edge along the top of the keys "cuts" the tiles, with sparks and key glow on every hit. Numbered manga bands on the white keys.
- Two big shaded gloves that really play the notes (fingering and hand paths come from the song's notes in plan.py).
- Background is a music edit: 6 moving scenes, cuts on the bar line, zoom punch and shake on the beat. Bold ink-outlined art.
- Hook "SOUND ON / WAIT FOR THE DROP", then 3-2-1 on the beat into the slammed, sliced song title in the middle.
- Last 5 seconds: THANKS FOR LISTENING / PICK THE NEXT SONG / comment it! Total over 1 minute.

**Changes with each song:** the theme (glove decoration, the 6 scenes, title), all drawn as original art, no copied characters.

**How to make one**
1. The user exports the song from the Falling Note app as a zip: Song.wav, Beats.txt, MIDI/Song.mid (channel 0 = right hand, 1 = left). The notes and sound must be from the same export.
2. `pip install skia-python mido scipy numpy`, then `export SONG=/path/to/unzipped/folder`.
3. `python3 plan.py` (check: tip error p95 0, off screen 0), edit scenes.py and the title/SEQ/CUTS/timings in render.py, set DUR in plan.py and the fixed times in audio.py to the song's length.
4. `python3 render.py still 3 5 20` -> still.jpg, look; `python3 audio.py` -> mix.wav; `bash go.sh 0 2 4 & bash go.sh 1 3 5` (325 frames each); concat, mux, crf 22.
5. Posting: Windsor tiktok_organic account _000ZdFMoAjyBMnHOthz5nwl4_QzxYwNlGlJ (watch_the_hands); host the mp4 on the watchhands branch. No AI label (his standing rule).

**Notes from the second video, The Perfect Pair (Dec 31, 2026)**
- He asked for a more 3D background and piano, saw a real-3D preview, and said to go back to the old animation style. Keep the flat ink-outlined look above.
- `songs/perfect-pair/` is the same style with a chill, comfy theme (two cats, 6 cozy scenes, heart gloves, 1:30). Start from it for calm songs.
- If he sends a Falling Note VIDEO instead of a zip: `ext.py` scans the tiles and `notes.py` turns them into notes; then line them up with the sound.
