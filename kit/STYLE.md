# Style guide and how to make a short

Newer examples: deer.js, rabbit.js, ball.js, almanac.js. Approved examples: parts/molasses.js, emu.js, dance.js, roy.js. **Read two of them fully before writing a new one, and copy their structure.** Never change the look: base/, engine/, parts/extra.js, beasts.js and song.js are shared. Only add to them, and only when an old film still previews the same.

## LENGTH OF SHORTS: 1 minute 30 seconds (the user, Dec 28, 2026, 9 PM: "from now on, every short, a minute and 30 seconds")
- Every new short on every channel, What Iffer shorts too, is 85 to 95 seconds, never under 61. He wants this because TikTok pays only on videos longer than one minute. This beats every older line below that says 60 seconds, "exactly 60", "50 to 60" or "55 to 60".
- Scale the rest to fit: about 190 to 220 spoken words in 15 to 18 short lines, speech of about 80 to 85 seconds, and about half again as many shots. Use the extra time for one more turn in the story, not filler or a slower pace. The hook still lands in the first 3 seconds.
- Check before a short goes out: length 85 to 95 seconds. Work out the total with the build script before rendering, as for long-video chapters, which already run 70 to 95 seconds.

## The look
- **Respawn Clips (the user, Dec 28, 2026): use the 3D "Torchlight epic" look (the knight film: firelight, metal, embers, red cloth, burning sky), not the painted look. The Lost Battalion (video 8) was posted in the old painted look before this was settled.**
- **NEW LOOK FOR SHORTS (v2), Dec 28, 2026. The user asked for animation "1000 times better", so every new short is made with v2: real 3D characters. The old paper look (build.py) stays only for long videos until he says otherwise.**

- **CHANNEL LOOKS (the user chose them on Dec 28, 2026; this beats every older line about the look of shorts). He rejected the big round toy heads. Every new short sets the look of its channel as the first key in @@META:**
  - All Around Clips TikTok and A.R.C YouTube: `"look":"dusk"`: normal body proportions, a glowing city or world at dusk, warm street and window light, clean bold captions, no comic effects.
  - Respawn_clips TikTok and Respawn Clips YouTube: `"look":"torch"` ("torchlight epic"): firelight, embers, burning red and orange sky, metal, carved cream and orange captions.
  - THE_WHAT_IFFER keeps `"look":"toon"`.
  - The approved clips are kid.mp4 and knight.mp4 in his private page "Channel art styles" (claude.ai/artifact/5q8MD3MC1j4ugLjHzByjiu). Their code was never saved here; dusk and torch in v2/stage.js and v2/people.js were rebuilt to match them. Models: parts/donut.js, quad.js (dusk), bands.js, samoa.js (torch).
  - **THE REFERENCE PICTURES (added Dec 28, 2026, 9 PM): kit/ref/dusk-approved.jpg and kit/ref/torch-approved.jpg are frames of the two films he called perfect. Look at them before drawing and hold your frames next to them before a video goes out. What makes them his look: strong coloured light with deep shadows (orange and purple dusk, or firelight on dark), glow and haze, a detailed world behind the people, styled hair and clothes. A flat, evenly lit bright room with plain smooth people is NOT the look, even with "look":"dusk" set. Long videos 9 and 10 as first drawn fail this (see "rework" in LONG.json), so do not use their chapters as models of the look.**
  - `movie()` in stage.js turns any bright sky into dusk or firelight by itself; dark skies stay dark. Read his memory notes on the channels before a run: he picks looks in chat.
  - Shared helpers added: `kitty` (fluffy cat), `soundRings`, `roomA` (living room) in things.js; "meow" events in song.js. Never name a helper `face`, `act` or `guy` in a film: it replaces the engine's own.

## POV 101 (LOCKED by the user, Dec 30, 2026: "that will forever be the animation", then "lock in the style")
For POV_101 on YouTube (account 296595) and pov_101__ on TikTok. This is the only POV 101 look. Never use the older ones: the gladiator test, the flat white-face cartoon, or the anime "Every Rank" / Jujutsu look.
- **Hold every video next to these before it goes out:** `kit/ref/pov101-approved.jpg`, and the approved film `pov101-faceless-creator.mp4` on the `pov101` branch ("Your Life as a Faceless AI Creator"). If a frame would look out of place there, fix it.
- People: flat 2D cartoons, thick dark ink outline with a thin white edge, big head, small bean body, thin stick arms and legs, simple expressive faces. Never 3D, anime or realistic people. Original characters only.
- World: real 3D with textured stone, wood, grass and water, soft haze, light beams, glossy reflections, and rain, snow, dust or confetti in the air.
- Map: a giant themed landmark that fits the topic, new each video and never the pyramid again (user, Dec 31, 2026; example: a giant clock tower for New Year's). Keep the numbered pins joined by a dotted line and the red YOU marker. The scenery around it also fits the topic. Mountains and city buildings need sharp, detailed texture up close and far away.
- Story: "Your Life as a ...", told to "you", six named levels climbing the pyramid, each explained with a joke, twist at the end. Strong 10-second hook.
- Camera (user, Dec 31, 2026): between levels it still pulls far out to the map and flies down into the next one. Inside a level, use varied, deliberate angles (low hero, overhead, close-up, over the shoulder, wide) and never the same angle twice in a row. The star keeps moving, with sudden jumps to new places when the story allows.
- Light: each level has its own time of day, weather and color.
- Text: big slanted comic titles (Bangers) with a thick black outline and shadow; small bold white captions, 1 to 3 words, lower third.
- Narrator voice Knox, always (Higgsfield preset voice `195e386a-cb61-5c1b-a53b-0e2f0669c408`, model auto, use_case voiceover; the user chose him on 2026-12-31 and disliked the old Kokoro voice). Music adds a layer per level and drops out before punchlines.
- Shorts are 9:16, 1:30, with no thumbnail. Long videos get a thumbnail.
- What changes each video (the user, Dec 30, 2026: that video is "perfect", and every POV 101 video or Short must come out using everything that is in it): the story for the topic he gives, with the places and side characters it needs, plus only what he asks to change. Keep everything else the same. Main character: always the paper bag man; only his outfit changes to fit the story (the user confirmed this).
- **Newest engine: `kit/pov101/newyear/`** (read its README first and start new videos from it; look: `kit/ref/pov101-newyear-look.jpg`).
- **Engine: the real working code is in `kit/pov101/`** (read its SKILL.md first). Always start from a copy of it. Never redraw the look from scratch.

## THE WHAT IFFER STANDARD (the user's master prompt, Dec 28, 2026: "apply these standards to every future short")
- Exactly 60 seconds, 9:16. Target 4K and 60 frames a second where the machine can do it. No intros, logos or filler.
- Story clock: 0-3 s hook (an unbelievable "what if" question over the wildest event), 3-10 setup, 10-20 escalation, 20-35 chaos, 35-45 twist, 45-55 climax, 55-60 payoff that links back to the first frame. At least three WOW moments. Something new to look at every 1 to 3 seconds, and never the same camera angle twice in a row.
- Characters: no stiff or looping movement. Fingers, eyes, brows, mouth, shoulders, breathing, blinking. Hair and clothes react. Weight, momentum, gravity. Real lip sync. Each character has their own look, way of moving and voice, and the same look in every shot. They touch and react to the world.
- World: foreground, middle and background in every shot, moving clouds, trees, water, smoke, debris and people. Things break. The light changes with the story. No empty or flat backgrounds.
- Camera: mix orbits, close-ups, first person, over the shoulder, low hero angles, aerials, tracking, slow motion, fly-throughs, shake on impacts, focus pulls.
- Voice: 125 to 150 words, energetic and natural, louder and softer with the story, pauses before big moments, different voices for characters.
- Sound: real effects for steps, wind, impacts, cloth, breaking, whooshes, deep bass and background, placed left/right and near/far. Original music that builds, peaks at the climax and goes quiet just before big impacts.
- Captions: 2 to 5 words, key word in colour, gentle pop, away from faces.
- Before delivering: watch the rendered film and fix stiff movement, weak faces, glitches, flat places, repeated angles, sound or caption errors. Render again if needed. Never claim a check that was not done.
- The user's words: prioritise quality, originality and emotion. Do the improvements, do not just describe them.

## v2: how to make a short with 3D characters
- Models to copy: parts/mosq.js, worm.js, bomb.js, grape.js. Engine: v2/stage.js (light, focus, glow, shapes, sea, clouds), v2/people.js (characters), v2/things.js (shared props), v2/end.js (captions, titles, cuts). Only add to them.
- Steps: lines.json, `python3 voice.py NAME`, write parts/NAME.js, `python3 build3.py NAME`, `python3 look.py NAME [shots]`, fix, `bash go.sh NAME file-name` (25 to 35 minutes a film). Never run build3.py on a film that is rendering.
- People: `g = guy(scene, {skin, hair, hairc, top, legs, dress, hat, glasses, beard, coat, k: size})`, then every frame `act(g, x, z, turn, t, {pose, mood, look, gaze, talk: talk(t), set: {...}})`. Moods: calm smile joy shock worry sad angry smug think asleep. Poses: idle walk run cheer dance shock cover point up wave think hold armout eat sit crouch pull lean. A change of pose glides with `from` and `k`.
- Framing: the picture is about 0.39 x distance wide, so two people side by side need the camera 5.5 to 6.5 away, three need 6 to 7. Aim the camera (l) below the faces so they sit above the captions (captions are at 72 percent of the height).
- Every shot: the camera moves (`cg`), somebody or something acts, and something small moves in the air (rain, dust, bubbles, confetti, hearts). Change the picture every 2 to 6 seconds. Cut type 2 is a whip pan.
- `ap` is the focus blur (0.2 for wide, 1 for close), `fz` how deep the sharp zone is.
- Mistakes already made: a long shape with a round head standing upright looks rude, so give creatures a clearly different shape; hands hold things only if the prop follows `g.hand[1].position` (times the size `k`); heads poke through tables, so check heights; flat round discs look like lily pads, use many small blobs; a file made with `cat > file` and no text waits forever.

- 1080x1920, 30 fps. Painted 2D people with thick dark outlines standing in a 3D world. Warm light, soft film grain, big sky.
- Rhythm: wide shots and big face close-ups alternate, about 14 to 17 shots. Something moves in every shot.
- Line 0 is the hook over the wildest picture. Line 1 is the gold and red carved title card. The last line is the payoff.
- Captions: automatic, 2 to 5 words, white then gold, in the lower third. Keep important things out of y 1300-1500.
- Voice: Kokoro voice 5 (voice.py). Music and effects: made in code by parts/song.js. Never use other people's music, footage, characters or logos.

## Picking topics (changed Dec 26, 2026, 8:35 PM: this replaces "history only")
The user's words: don't just make them about history, make them about things that are already trending.
- Every video starts from something people are searching for, sharing or arguing about RIGHT NOW, in the last 7 days or so. History is welcome when it connects to a trend ("the real story behind ..."), but it is no longer the default.
- Find trends the same day. Check at least three of these: https://trends.google.com/trending, "most searched on Google" news for today, https://virlo.ai/trends (TikTok, updated often), a search for "viral this week" plus the month, science/space/animal news from the last week, big releases, sports events and holidays happening this week. If a page does not open, search for the same thing.
- Write down for each video: the trend, where you saw it, and the date. A topic with no proof that it is trending now does not count.
- Then find the surprising TRUE story inside the trend that most people do not know. Tell that; do not just repeat the news. Good shapes: "why everyone is suddenly ...", "the real story behind ...", "what nobody tells you about ...", "this just happened and it sounds fake".
- Mix it up: the 4 shorts of a day come from at least 3 different areas (science, space, animals, tech, games, sports, food, money, internet, places, history ...).
- Skip trends that need things we cannot use: lip-syncs and dances to somebody's song, movie, game or anime characters, logos, clips. A popular game or movie can still be the subject if the story is about real facts (how it was made, a record, the real place behind it) and every picture is our own invention.
- Skip: politics and elections, wars going on now, fresh tragedies, crimes and accusations, private people, gossip, health or money advice. For living famous people: only well-reported facts, never made-up quotes, and do not draw someone meant to look like them; show the event, the crowd or the object instead.

## The story
- True, surprising, easy to follow. 125 to 145 spoken words in 10 to 12 short lines, 55 to 60 seconds. Plain words, short sentences.
- Check every fact against at least two good sources, and check that nothing changed since they were written. Leave out what they disagree on, or say "about" or "reportedly". The caption and title must not claim more than the video.
- Treat real deaths with respect: no gore, no jokes about victims, no suicide or self-harm topics.
- Never repeat a topic in PUBLISHED.md.
- The art style, narrator, captions and music stay exactly the same whatever the topic is. New sets and props are drawn in the same painted look.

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
- Speech of 53 to 55 seconds is the most that fits: voice.py leaves a short silence in every line, so use pads of about 0.2 to 0.35 and check the length with build.py first.
- In a wide shot keep people within x -1.3 to 1.3 near the camera, or the edges cut them. Look a little lower (camera target y about 2.5 to 3.3) so animals and props sit above the captions.
- Soft light cannot be painted inside a sprite (it gets a hard edge). Add it in the set, like glowAt in deer.js.
- Rabbits need their own close-up (closeR in rabbit.js), the normal one shows only the ears.
- Anything with a year printed on it (books, signs) must match the year of the scene.
- Never wait with `pgrep -f "go.sh NAME"` inside `bash -c`: it finds itself and waits forever. Put the renders in one script, one after the other.
- `"long":1` in @@META lets a short use the helpers in parts/long.js. `python3 look.py NAME` works for shorts too and is the fastest check.

- `Gm('name', () => 0)` reuses a shape another set made. If the render starts later in the film, that set was never built and the render stops there again and again ("addEventListener is not a function"). Always give Gm the full recipe. When a render stops, read out/r.log first, then continue with `bash go_resume.sh NAME file-name` (keeps the finished part files).

- Added Dec 29, 2026: `parts/short.kit.js` (write `@use short.kit.js` under @@CAST) holds the approved hero (`hero()`: teen, swept-up hair, blue zip jacket), city blocks with lit windows (`bld`), street lamps, palms, flames, bushes. New sounds in song.js: events starting honk, trump (elephant), bell, splash, whoosh. Newer model films: taxis.js and tusk.js (dusk), prince.js and fireball.js (torch).
- For the approved colours use `keep: 1` in world() with your own dusk or torch sky, plus a blue or purple `back` light. Torch films drawn with only orange sand and orange walls turn into one flat orange: keep walls grey-brown, fog dark purple.
- Glow adds up. Headlights, candles, halos and point lights that look fine alone wash out faces and signs when several overlap: start with halo opacity 0.3 to 0.5 and point lights of 3 to 8.
- An elephant trunk (or any long round shape) sticking up without the face in the picture looks rude. Always show eyes and ears with it.
- Check the very first frame, and the last second of every long camera move: people get cut off or the picture burns out there, and look.py (middle of the shot) does not show it.
- To redo one shot in a finished film: fix it, run build3.py, delete only the f_NAME/partN.mp4 files that hold it (300 frames each) and run go_resume.sh. Start renders with `setsid nohup bash script.sh`, or the 10-minute command limit kills them.
- Adding files to the `media` branch without downloading the others: fetch it with `--depth 1 --filter=blob:none`, then read-tree, hash-object, update-index, `write-tree --missing-ok`, commit-tree and a normal push.
- Real speed: about 47 minutes to render a 90-second film alone on the machine.

- Added Dec 30, 2026: more shared helpers. `flora.kit.js` (anything covered in flowers: `flowers`, `fegg`, a dragon and a snail float, `handAt` = where a hand is in the world), `manatee.kit.js` (`fuse` glues shapes into one for big herds, `herd`, `manatee`), `elephant.kit.js` (`tusker`), `night.kit.js` (torch worlds `NT` and `IN`, `stoneWall`, `archWin`, `brazier`, `wolfman`, `sack`, `deadTree`). Newer model films: rose.js and mana.js (dusk), wolf.js and drac.js (torch).
- White or grey hair on pale skin disappears in torch light (people look bald): give them dark hair, and only a white moustache and brows (`old: 1`).
- A see-through light beam washes out the whole picture when the camera is inside it: opacity 0.02 to 0.04.
- Tied-up horses seen from behind look rude: turn them sideways, faces toward each other.
- A film with thousands of small bright shapes comes out over 100 MB: encode it again at about 6400k before it goes on the `media` branch.
- Real speed on Dec 30: all four films drawn in about 90 minutes while the first one rendered; a 94-second film renders in about 35 minutes alone and about 50 while other films are being previewed.

- Added Dec 31, 2026: newer model films: ghost.js and dent.js (dusk), hanno.js and lava.js (torch). Reusable pieces inside them: `home` (house whose lights go out), `lines` (power pole and wires), `truck`, `spook`, `beav`, `bee`, `eagle` in ghost.js; `globe` (Earth with real continents and a glowing shield), `satel`, `hubble` in dent.js; `river`, `jet`, `blast` (the approved orange explosion), `bomber` in lava.js; `chow`, `basilica`, `arcade`, `pope` in hanno.js. `tusker` now takes colours (c, d, pk, lid) and can `kneel` and `rear`.
- White fur turns orange in torch light: paint it pale blue (#c6d2ff) and it looks white. Fur needs thousands of thin tufts, a few hundred thick ones look like a sunflower.
- Lava, fire and glowing liquid come out flat yellow very easily: glow() of 1.0 or less, dots op 0.3 to 0.5, and paint the picture dark orange and red, not yellow.
- Words on signs inside a scene must fit at the START and the END of the camera move, not only in the middle (the HILO sign was cut and three parts had to be rendered again).
- New tools: `bash stills.sh NAME t1 t2 ...` (exact moments side by side), `bash q1.sh FILE.mp4 entry.json` (film to the media branch without force, link check, waiting list, commit, push).
- Real speed on Dec 31: a 92-second film took about 45 to 50 minutes, two while drawing. All four were drawn in about 50 minutes.

- Added Jan 1, 2027: newer model films: icehorse.js and houseb.js (dusk), pisa.js and eclip.js (torch). New kit `horse.kit.js`: `pony` (a good horse with a moving face; walk, gallop, worry, look), `loft` (one smooth skin through ovals, for any animal), `strapB` (a strap or rope that follows hands), `inW`. Reusable pieces inside the films: `hboat` (two-story house on a dock), `liner2` (airliner), `tug`, `rainS` in houseb.js; `pisaT` (the Leaning Tower), `under` (ground cut open) in pisa.js; `soldier`, `war`, `army` (crowds with shields and spears), `eclipse` and `dim` (turns a burning sky into eclipse night) in eclip.js; `axe` and `swing` in icehorse.js.
- The ground of a cutaway must stop behind the cut, or it hides everything below it. Mountains made with land() must start at height zero at their front edge, or only a thin line shows.
- Two flat discs at the same far distance flicker into each other (the moon over the sun): draw both in one shader.
- Light-coloured houses burn out yellow in dusk light: paint them a darker beige, window glow 0.4, point lights 5 to 7.
- People stand at x -1.5 to 1.5 only when the camera is 8 or more away from them. Check the width before drawing.
- For a story that is still going on, say "days later", not a date, so the line is still true when the film is posted.

## Must pass before posting
Look at final.png and at full-size frames of any shot you doubt. Post only if all of these are true: every fact was checked; no cut-off heads, odd props or empty shots; captions spelled right and matching the voice; length 50 to 60 seconds; go.sh reported no black, frozen or silent stretch and max volume below 0 dB. If one fails, fix it and render again. If it still fails, do not post it, and say so.

## Channels (Windsor connector)
| Channel | connector | account id |
|---|---|---|
| All Around Clips TikTok | tiktok_organic | _000gEeyPzGCZewmKdMxh1mIlrA5-Lz3i5h1 |
| Respawn_clips TikTok | tiktok_organic | _000M21l8mobUazuHQxMvNETliY6JrbQ-ONM |
| A.R.C YouTube | youtube | 272643 |
| Respawn Clips YouTube (a person at the centre of the story when there is a good one) | youtube | 272920 |
| THE_WHAT_IFFER YouTube (added Dec 27, 2026) | youtube | 280054 |

**THE_WHAT_IFFER posts only "What If" videos, nothing else (the user's rule, Dec 27, 2026).** See "If a video is a What If" below.

YouTube: public, not made for kids, category 27, title under 70 characters ending in #shorts. TikTok: caption with 4 or 5 hashtags, is_ai_generated false. Carlos's rule (Dec 28, 2026): no AI label, AI hashtag or "made with AI" line on his videos, YouTube or TikTok. This is fine for our cartoons; both platforms still require the label on realistic AI images, video or voices of real people, so if a film ever has those, hold it and ask him.
Windsor needs a public link. Shorts go on the `media` branch, long videos on the `long` branch. Every file must be under 100 MB.

## Posting a short (as soon as it passes the checks)
- Copy it into a folder that holds only today's shorts, then in that folder:
  `git init -q -b media && git add -A && git commit -qm media && git push -f https://github.com/watermelone95-pixel/clips media`
- Link: https://raw.githubusercontent.com/watermelone95-pixel/clips/media/FILE.mp4 (check it answers 200 with the full size before posting).
- Post it, then add it to PUBLISHED.md straight away, commit, `git pull --rebase origin main`, push. That way it can never be posted twice.
- **Right before every post, run Windsor's get_action_history and look for the same file name, and read PUBLISHED.md again.** A run can restart in the middle and forget that it already posted (Dec 28, 2026: the cat short went out twice).
- `kit/QUEUE.json` lists finished videos that could not be posted (limit, sign-in). Try those first next time, and take them out once posted. Keep their files on the branch.
- Force-push only `media` and `long`, never `main`. The shorts run and the long-video run can overlap, so always pull with rebase before pushing main.

## Long videos (16:9, 9:45 to 10:30 minutes)
Length changed on Dec 27, 2026: the user wants 10-minute videos now, not 15.
- Built from 7 or 8 chapters of 70 to 95 seconds, including a short cold open. Each chapter is its own film in the kit, named L<number>_<two digits>, for example L1_03, with `"format":"16:9"` as the first key in @@META. Same steps as a short, but finish with `bash chapter.sh NAME`, then `bash join.sh OUT NAME1 NAME2 ...`.
- About 1450 to 1600 spoken words in all. The first 5 seconds are the wildest moment of the whole video, with no "welcome back". Each chapter: hook line, title card on line 1 (countdown number in the title, such as "NUMBER 7"), 18 to 28 shots, a surprise, an ending that makes you want the next one. Save the best for last. One short, natural call to action at the end.
- Widescreen shows about three times more to the left and right than a short. Build sets out to x = -14..14 near the back and look for empty edges. Spread people across the picture; use the `x` option in close() (about -380 or 380) so faces are not always in the middle.
- The topic follows "Picking topics" too: one trending subject told in depth, or a countdown around it. Pick one that will still interest people next week.
- New stories only: nothing from PUBLISHED.md, and no scenes copied from earlier videos. Shared helpers and building pieces are fine.
- Progress lives in `kit/LONG.json`, so work survives if a run stops: {"number": 1, "channel": "...", "title": "...", "chapters": [{"name": "L1_01", "topic": "...", "status": "todo|drawn|rendered"}], "heartbeat": "UTC time", "timings": "..."}. After every chapter: put its chapters/NAME.mp4 on the `long` branch (keep the earlier ones there), save its parts files on main, update LONG.json, push.
- Before posting, watch it as frames: one every 5 seconds in contact sheets, plus every chapter join. Check the sound with silencedetect and volumedetect.
- Thumbnail: 1280x720 JPG under 2 MB, one huge face or strange object, 2 to 4 giant words, readable at phone size.
- Description: 2 sentences, chapter times starting at 0:00, sources, 3 hashtags. Title under 70 characters, true, no #shorts.
- Tools made for long videos: `python3 look.py NAME [shot numbers]` draws one frame per shot into f_NAME/out/look.png in under a minute (look at every chapter this way before rendering). `queue.sh` renders a list of chapters one after the other while you draw the next ones. `parts/long.js` and `parts/beasts_long.js` hold shared widescreen helpers (rooms, seas, ships, planes, a raft, tents, maps and papers with `sheet`/`drop`, two people with `duo`, stamps, speech bubbles) and are added to every 16:9 film by itself. Write one cast per video in `parts/L<number>.cast.js` and put `@cast L<number>.cast.js` under @@CAST. `"title":0` in @@META is for chapters with no title card, so line 1 keeps its captions.
- Real speed (Dec 26, 2026): script and fact check about 20 minutes, drawing about 4 minutes a chapter, rendering about 20 minutes a chapter, so one long video renders for about 4 hours. Two a day fit in one run only because the second is drawn while the first renders.
- Mistakes already made once in long videos: never run build.py on a chapter that is rendering; count the total length with build.py before rendering anything (pads and extra lines are cheap then, not later); a period inside a caption ("Mrs.") splits it; the sea must sit higher than twice its wave height or the ground pokes through; animals and sitting people need a smaller `y` in close(); children need `kid`, or they look like tiny adults; things hanging in front of a face hide it.
- After join.sh, rebuild the sound as one track (decode every chapter, concat, one AAC encode at about 124k): copied AAC clicks at the chapter joins. Keep the file under 97 MB.

- Finishing a 3D long video (learned Dec 29, 2026): `q8.sh` renders and pushes, then `bash enc.sh NUMBER LASTINDEX 1100` compresses every chapter to AV1, then `bash fin.sh NUMBER LASTINDEX out-name` joins them with one sound track, prints the chapter times and checks black, frozen and silent parts. Aim for under 97 MB.
- Never compress while a chapter renders: the render starves, times out and starts over (one chapter took 63 minutes instead of 16).
- Have the finished script fact-checked a second time, by a helper that has not seen it written, BEFORE rendering. On Dec 28 that found 8 wrong or shaky lines after the first check. On-screen labels count too.
- Fixing one line in a rendered chapter: record the line, pad or squeeze it to the old length, render only those frames (`F0=600 F1=720 node engine/render.js video`), and splice them in with ffmpeg trim and concat.
- The backup copy of a busy chapter can pass GitHub's 100 MB limit and block the push. Lower the quality (crf 22) for those.

## If a video is a "What If" (one possible shape, only when the trend fits it)
- One big question, told to "you". The same hero is in the whole video (one face, one outfit that wears down as things get worse), so people care what happens to them.
- It is a story on a clock: "the first second", "8 minutes later", "day 3", "one year later". Put the time on screen as the chapter title card. Every chapter ends on a question or a new problem, and things keep getting bigger. The best twist comes last.
- Open in the middle of the wildest moment, then ask the question, then go back to the first second.
- The science is real even though the event is made up. Check every number against two good sources, say "about" or "scientists think" where it is a guess, and say "nobody knows for sure" when that is true. Never state a guess as a fact.
- No gore, no real people, no real companies. Danger and loss are fine; end on something hopeful or amazing.

## Saving the plan limit (it stopped three runs on Dec 26, 2026)
The user's Claude plan has a 5-hour limit that all runs and his own chats share. When it is hit, a run just stops.
- Push after every script, every drawn chapter and every rendered chapter, so the next run can continue.
- Read files once. Look at each chapter one time with look.py, fix everything you saw in one edit, and look again only at the shots you changed.
- While something renders, wait with one long sleep per check (about 9 minutes), not many short ones. Do not print long logs.
- Finish and post one video before starting the script of the next one.
- Newer lessons (video 5 and 6, Dec 27, 2026): one set can serve many shots when people and camera come from the cut: copy `troupe`, `camO`, `screenW`, `tag5` and `tt5` from parts/L5.sets.js. Put a video's own animals in parts/L<number>.beasts.js and its places in parts/L<number>.sets.js, build.py adds them by itself.
- A circle radius that comes from ease.outBack can be a hair below zero and stops the render halfway: use Math.max(0, ...). look.py does not catch it.
- Animals drawn facing right get a dark face (the light comes from the left): draw them facing left and flip.
- Thin gold or green stamps are hard to read on bright pictures: use `tag5` (dark text on cream paper).
- Windsor's daily YouTube quota can run out in the evening (it resets at midnight Pacific, 3 AM Eastern). A finished video then waits in QUEUE.json.

## v3: how to make a What Iffer short (toon look, 60 fps, many voices, real sound effects)

Model film: `parts/spin.js`, `parts/spin.lines.json`, `parts/spin.sound.py` ("What if Earth stopped spinning for one second?"). STEPS: `python3 voice3.py NAME` (voices narr, you, pal, man, gran, crowd), `python3 build3.py NAME`, `python3 look.py NAME [shots]`, `python3 parts/NAME.sound.py` (all effects and music, `v3/snd.py`), then `go60.sh NAME out-name` alone on the machine (about an hour).
- First line of the film: `//@@META{"look":"toon","fps":60,"dur":60,"lead":0,"at":[start of every line],"ev":{name: seconds}}`. Time the events first, then the sounds use the same numbers.
- `you()` + `actY()` draw the hero. `aim: camera position` turns the head to the camera: use it in every flying shot, or you see a black ball without a face. `clr: 1` in the square keeps things from flying into the lens.
- `act()` now resets the body's tilt on every call: set `root.rotation` after it, never before.
- Keep heads above the middle of the frame: captions sit at 60 to 66 percent of the height.
- `dots(... {normal: 1})` become hard cartoon bubbles in the toon look (foam, smoke) when op > 0.4. In shaders write pow(max(0., x), n): a negative number makes white dots.
- Look at the film every half second (`render.js stills`, 120 frames) before the long render.

## POV 101 storytelling (asked for on 2026-12-31, reference: "Your Life as Every Bloods Rank" by Iceberg)
Learn the way it is told, never copy its words. Second person, present tense, short serious sentences, exact numbers and details.
Each level: say who and where you are now, what you gained, what it cost, then end on one hard line. The arc carries over from level to level, and the last level pays off the first.
Deadpan: funny pictures, serious voice. Example: `kit/pov101/newyear/story-v2.txt`.

## WATCH THE HANDS (TikTok piano channel, look locked by the user on 2026-12-31)
Every video uses `kit/watchhands/` exactly: read its README.md first. Look: neon blue/red tiles, real 3D human hands in blue and red sleeves, sunset clouds (from The Perfect Pair). Only the song, title and timings change. `old-style-1/` is the retired glove look, do not use it.
