# Fried videos: notes from the other chat (pasted by Andrew, Dec 29)

## Style
- 3D clay-looking characters with big heads, vertical 1080x1920, about 50-68 sec
- Opens with "You're so fucking geeked, ..."
- One dumb decision he never admits, gets worse every 3-4 sec, ends on a callback
- Deadpan narrator, swearing in the audio, "f*cking" in the captions
- Captions 1-3 words at a time, new shot about every 2 sec
- He's a college-age adult with red eyes. Never show drug use
- Original characters and stories only

## Characters
- You: curly dark hair, teal hoodie, red half-shut eyes (in every video)
- Wrong Class: Rafael, his mom, the teacher, lunch guy
- Brenda: old lady, store boss, the real Brenda
- Gary: Gary the horse, waving guy, taxi driver, auctioneer, landlord
- Haircut: barber, bride, priest, grandma

## Voices (ElevenLabs eleven_v4, stock voices only, no clones)
- Narrator: Dan XA3P1cj7XJexe6Zq0ATX
- You: Xander hxthX8FrjxmmGckq4gDK

## Status
- Wrong Class: new version on YouTube; old one on TikTok (Andrew deletes it in the app)
- Brenda: posted on TikTok and YouTube
- Gary, Haircut: finished, NOT posted. The other chat handles them; don't post them

## Ideas not made yet
- You laugh at a joke you didn't hear and now you have to explain it (MADE: joke.mp4, Dec 31)
- You say "no worries" to a cop and now you're his partner (MADE: cop.mp4, Dec 31)

## Made by this session
- Waiter ("you too"), posted Dec 29: TikTok 7724639549422308622, YouTube 9qI9UfZkAr4
- Minivan (wrong Uber, family vacation): posted Dec 29, YouTube jAYx4RLRWqk, TikTok 7724765799096913165
- Phone call (fake call → business deal): posted Dec 29 3:06pm Central (all four at once)
- Door (held the door way too long, it was automatic): YouTube reposting Dec 30 noon; TikTok posted Dec 29, repost once deleted
- Wave (waved back, now your name is Tyler): YouTube reposting Dec 30 7pm; TikTok posted Dec 29, repost once deleted
- Elevator (wrong floor, it's a dentist, now you're Brian): YouTube reposting Dec 31 noon; TikTok posted Dec 29, repost once deleted

## Pipeline
Script > ElevenLabs voices > three.js scenes > headless Chromium frames > ffmpeg (beat, SFX, captions). Scene code lives only in the other chat's workspace.

## Rules for this session's daily run
Don't post ball videos or fried videos unless Andrew says so.

## YouTube cleanup (Dec 29)
All 59 old physics Shorts/videos on the YouTube channel were set to PRIVATE (not deleted) via Pozy updatePostMetadata, so the channel shows only fried videos. To restore one, set privacyStatus back to "public". Left public: Brenda (Q-egz1vNGpI), Wrong Class (cF5m5s2-rcI), the two old "fried" episodes (qE_ppmLWT34, QXlYaACrCfY), the bubbles history video (BR7Fadnqt1c). The user's 5 personal unlisted videos were not touched.
- Fan idea (YouTube @Topgun327mav): you get in the wrong ski lift at Big Bear and end up running the lodge

## TikTok sound rule (Jan 1, from Andrew)
Every TikTok gets "Voyage Voyage" from the TikTok sound library, very quiet in the background.
It is not in the commercial library the API can attach, so every TikTok post is scheduled with
tiktokSettings.draft=true (goes to Andrew's TikTok drafts/inbox). Andrew adds the sound in the app,
turns it way down, and posts. Never bake the song into the mp4.
