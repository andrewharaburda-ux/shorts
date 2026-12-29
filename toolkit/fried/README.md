# Fried videos toolkit

Everything needed to make the "You're so fucking geeked..." 3D clay videos: characters, sets, animation, sound and rendering. The style rules are in `brand/fried_notes.md`.

## Setup (once per machine)

    bash toolkit/fried/setup.sh

Needs Node, Python 3 and ffmpeg.

If setup can't download Playwright's Chromium (blocked network), point the renderer at an installed one: `export FRIED_CHROME=/opt/pw-browsers/chromium` (any Chrome/Chromium path works). Unset, it uses Playwright's own browser.

## What's here

| Path | What it is |
|---|---|
| `lib/base_main.js` | The core: clay character builder `mk()`, faces `F()`, posing `P()`, lights, camera `look()`, captions. Also the whole Wrong Class episode |
| `lib/base.py` | Hands that core to new episodes, plus the car, town, sign, walk and arm-up helpers |
| `lib/cutlib.py` | Cuts voice takes into lines, checks them with Whisper, writes `tl.json` |
| `lib/get_takes.py` | Downloads finished ElevenLabs takes |
| `lib/mixlib.py` | Original 80s beat generator, sound effects, mixing |
| `lib/render.py`, `lib/cap.py` | Test sheets and full renders |
| `episodes/<name>/vo.py` | Script: line id, speaker, text, pause after it, shot name |
| `episodes/<name>/build.py` | That episode's characters, sets and shots. Writes `main.js` |
| `episodes/<name>/mix.py` | Its music and sound effects |
| `episodes/<name>/tl.json` | Final timing of the finished video |

`characters.jpg` shows the cast.

## Where each character lives

- **You**: `me` in every episode. Skin 0xe9a779, shirt 0x1fa68f, hair 0x2a1712, `hs:'curl'`, `red:.62`, `hood:1`. Copy this line exactly
- **Rafael, his mom, the teacher, lunch guys**: `lib/base_main.js`
- **Old lady, store boss, real Brenda**: `episodes/brenda/build.py`
- **Gary (`horse()`), waving guy, taxi driver, auctioneer, landlord**: `episodes/gary/build.py`
- **Half-haircut You (`HB()`), barber, bride, priest, grandma**: `episodes/haircut/build.py`

## Voices (ElevenLabs, model eleven_v4, stock voices only)

| Name | Voice ID | Used for |
|---|---|---|
| dan | XA3P1cj7XJexe6Zq0ATX | Narrator |
| xander | hxthX8FrjxmmGckq4gDK | You |
| jerry | rHWSYoq8UlV0YIBKMryp | Rafael, waving guy |
| lukas | wSqOdjeNqDrHcoK0zorF | Lunch guy, barber |
| yan | Q2gzVwjdWkBzRwZglnTV | Mom |
| goddess | QNk9jxzhu3lbAJjDvAN6 | Teacher, landlord |
| linda | 0mLOQqwA3kovxF1ID7z6 | Old lady |
| cobalt | 1sDiiDl7HEMvI0T00P5z | Store boss, taxi driver, priest |
| dusty | EMYWJ6jws25NB7xJgDxG | Brenda, auctioneer |

Raw voice takes aren't in the repo because it is public. Regenerate them if an old episode needs its audio rebuilt.

## Making a new video

1. Copy `episodes/gary` to `episodes/<new>` and write the script in `vo.py`. Aim for about 25-30 lines, one shot each.
2. Generate each character's lines as ONE take per voice, in script order, with direction tags like `[deadpan, quick pace]`. Two takes each. The words must match `vo.py` exactly.
3. Save the finished run's status answer to a file, then from the episode folder: `python3 ../../lib/get_takes.py status.json dan=XA3P1cj7XJexe6Zq0ATX xander=hxthX8FrjxmmGckq4gDK ...`
4. `python3 vo.py` cuts the lines and prints a match score for each. Below 0.8, read what it heard and redo the take if it's wrong.
5. Write the characters, sets and shots in `build.py`. Every shot name in `vo.py` needs a function in `X`, called with `(t, u, p)`: video time, seconds into the shot, and 0-1 progress. Hide any new prop in `reset()`.
6. `python3 build.py && python3 ../../lib/render.py sheet`, then LOOK at `sheet.jpg`. Fix cropped faces and anything hidden behind captions.
7. `python3 mix.py && python3 ../../lib/render.py <new>.mp4`
8. Get Andrew's OK before posting.

## Gotchas

- Frames are tall and narrow: about 2.6 units wide at camera distance 5. Two characters side by side need distance 7 or more.
- `T`, `D`, `E`, `S`, `R`, `W`, `H`, `M`, `P`, `F` are taken names in the JS. Don't redeclare them.
- Captions sit at 75% height. Keep props and signs above that.
- Episodes render at about 0.6 sec per frame per core. Run long renders in the background.
- `wrong_class`: the teacher's "Rafael?" came from its own separate take, so rerunning `vo.py` there won't match the posted timing exactly.
- Don't bake copyrighted songs into the video. The beats here are original.
