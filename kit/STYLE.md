# Style guide and how to make a short

Approved examples: parts/molasses.js, emu.js, dance.js, roy.js. **Read two of them fully before writing a new one, and copy their structure.** Never change the look: base/, engine/, parts/extra.js, beasts.js and song.js are shared. Only add to them, and only when an old film still previews the same.

## The look
- 1080x1920, 30 fps. Painted 2D people with thick dark outlines standing in a 3D world. Warm light, soft film grain, big sky.
- Rhythm: wide shots and big face close-ups alternate, about 14 to 17 shots. Something moves in every shot.
- Line 0 is the hook over the wildest picture. Line 1 is the gold and red carved title card. The last line is the payoff.
- Captions: automatic, 2 to 5 words, white then gold, in the lower third. Keep important things out of y 1300-1500.
- Voice: Kokoro voice 5 (voice.py). Music and effects: made in code by parts/song.js. Never use other people's music, footage, characters or logos.

## The story
- One strange, TRUE event or person. 125 to 145 spoken words in 10 to 12 short lines, 55 to 60 seconds. Plain words, short sentences.
- Check every fact against at least two good sources. Leave out what they disagree on, or say "about". The caption and title must not claim more than the video.
- Treat real deaths with respect: no gore, no jokes about victims, no suicide or self-harm topics, no living private people. No current politics.
- Never repeat a topic in PUBLISHED.md.

## Steps
1. `bash setup.sh`
2. Write `parts/NAME.lines.json`: a list of [caption, spoken text or null]. Spoken text writes numbers as words and respells hard names. Then `python3 voice.py NAME`.
3. Write `parts/NAME.js` with the five sections (@@META, CAST, SETS, CUTS, TITLE). In META, "pad" is the silence after each line, "ev" is {name: [line, seconds]}, and names starting boom, zap, gun, clunk or roll make that sound. "mood" is [line, chords (dark/sad/fun/jig/hope), seconds per chord, loudness, beat 0-2].
4. `python3 build.py NAME`, then `bash prev.sh NAME t1 t2 ...` with one time per shot. LOOK at f_NAME/out/check.png and fix it.
5. `bash go.sh NAME file-name` in the background (about 10 to 14 minutes). Result: done/file-name.mp4 and f_NAME/out/final.png. Render one film at a time.

## Mistakes already made once
- Poles with one crossbar look like crosses. Use the three-bar pole from emu/roy or none.
- Shiny balls do not look like liquid: use the rolling wave mesh in molasses.js.
- `Object.assign` cannot set a three.js position: use position.copy or position.set.
- The 'bowl' pose draws a soup bowl. See-through objects need depthWrite false.
- Close-ups need y about 400 and z of 1 or more, or the body is cut off at the bottom.
- An option read as `o.x` must become a real true/false (`!!o.x`) before it goes into .visible.
- Night and storm scenes need stronger light than feels right.

## Must pass before posting
Look at final.png and at full-size frames of any shot you doubt. Post only if all of these are true: every fact was checked; no cut-off heads, odd props or empty shots; captions spelled right and matching the voice; length 50 to 60 seconds; go.sh reported no black, frozen or silent stretch and max volume below 0 dB. If one fails, fix it and render again. If it still fails, do not post it, and say so.

## Channels (Windsor connector)
| Channel | connector | account id |
|---|---|---|
| All Around Clips TikTok | tiktok_organic | _000gEeyPzGCZewmKdMxh1mIlrA5-Lz3i5h1 |
| Respawn_clips TikTok | tiktok_organic | _000M21l8mobUazuHQxMvNETliY6JrbQ-ONM |
| A.R.C YouTube | youtube | 272643 |
| Respawn Clips YouTube (one real person per story) | youtube | 272920 |

YouTube: public, not made for kids, category 27, title under 70 characters ending in #shorts. TikTok: caption with 4 or 5 hashtags, is_ai_generated true.
Windsor needs a public link. Finished videos go on the `media` branch, which holds only the videos waiting to be posted (the user wants everything posted together once a day). A file must be under 100 MB.

## Making now, posting later
- `kit/QUEUE.json` on `main` lists every finished video that is not posted yet: [{"file": "name.mp4", "topic": "...", "channel": "...", "connector": "...", "account": "...", "title": "...", "description": "...", "caption": "...", "made": "date"}].
- **Add to the queue** (from the clone; keeps the videos already waiting):
  `rm -rf /tmp/media && mkdir /tmp/media && cd /tmp/media && git init -q -b media && (git fetch -q --depth 1 https://github.com/watermelone95-pixel/clips media && git checkout -q FETCH_HEAD -- . || true)`
  Then delete any file there that is not in QUEUE.json, copy in the new ones from kit/done, and
  `git add -A && git commit -qm media && git push -f https://github.com/watermelone95-pixel/clips media`
  Update QUEUE.json, commit it and push `main`.
- Link: https://raw.githubusercontent.com/watermelone95-pixel/clips/media/FILE.mp4 (check it answers 200 with the full size before posting).
- **After a video is posted**, take it out of QUEUE.json and add it to PUBLISHED.md straight away, commit and push, so it can never be posted twice.
- Force-push only `media`, never `main`.
