# EP 03 · audio fix (2026-12-20) · resolved by master v2

Martin heard that the voice in 0:00–0:39 sounds duller and then "breaks".
Measured with `node tools/podcast-audio-check.mjs` (per chapter) and a
comparison of Martin's lines only in EP 01, EP 02 and EP 03.

## What is wrong

| Chapter | Start | Sound ends at | "Air" (8.5–12 kHz vs. voice) | |
|---|---|---|---|---|
| 1 Ten connections | 0:00 | 7.8 kHz | −59 dB | muffled |
| 2 Welcome | 0:39 | 15.3 kHz | −32 dB | |
| 3 A week in browser tabs | 1:14 | 7.5 kHz | −64 dB | muffled |
| 4 BIM is the baseline | 2:39 | 15.5 kHz | −22 dB | |
| 5 The engine under the desk | 4:22 | 8.0 kHz | −63 dB | muffled |
| 6–10 | 5:38–12:28 | 15.5 kHz | −23 to −26 dB | |
| EP 01 / EP 02, every chapter | | 15.8 kHz | about −9 dB | reference |

1. **Scenes 1, 3 and 5 are cut above about 8 kHz.** That is a take downloaded
   at 16 kHz (it cannot hold anything above 8 kHz). They were among the scenes
   re-recorded on 20 Dec. So the sound changes at every chapter start between
   0:39 and 5:38: muffled, full, muffled, full, muffled, full.
   Equalizing cannot bring the missing frequencies back: those three scenes
   have to be generated again.
2. **The voice of the whole episode is darker than in EP 01/02.** Even the
   full-band scenes have 5–10 dB less above 8 kHz and the spectrum's center
   is around 1,200 Hz (EP 01/02: about 1,800 Hz for Martin's lines). EP 01
   and EP 02 were made in **Text to Dialogue**, while the EP 03 script
   suggested Text to Speech, which is the likely reason.

Loudness is fine (−16.4 LUFS, every chapter within 0.4 LU, peak −1.8 dBFS).

## What to regenerate in ElevenLabs

Same as EP 02: **Text to Dialogue**, one speaker (Martin's Professional Voice
Clone), **Eleven v4**, stability around the middle, similarity high. Download
every take at **44.1 kHz** (MP3 44.1 kHz 192 kbps or PCM 44.1 kHz), never
16 or 22 kHz. Text: `script.md` / `scenes.json` in this folder, unchanged.

1. **Test first:** generate Scene 2 ("Welcome") this way and send it. I
   measure it against EP 02. If it matches EP 01/02 (air about −9 dB,
   sound up to about 16 kHz), the whole episode should be generated this way
   so that it sounds like the earlier ones.
2. **Minimum:** scenes 1, 3 and 5 again, so that EP 03 at least sounds the
   same from start to end.
3. Master as before (each scene to −16 LUFS, 1.6 s after Scene 1, 0.85 s
   between the others, MP3 44.1 kHz 192 kbps) and deliver the MP3, `.md`,
   `.vtt` and `chapters.json` again. New takes change the timing, so the
   transcript, captions and chapters must come from the new master.

## Test of Scene 2 (2026-12-20)

Two takes of Scene 2, `…_Martin Motlík_pvc_s50_sim90_v4.mp3` (A, 38.9 s) and
`… (1).mp3` (B, 34.2 s): PVC, stability 50, similarity 90, Eleven v4,
MP3 44.1 kHz 128 kbps mono.

| | Ends at | Air (check tool) | Centroid | 8.5–12 kHz | 12–16 kHz |
|---|---|---|---|---|---|
| Take A | 15.3 kHz | −25 dB | 949 Hz | −21.4 | −27.7 |
| Take B | 15.5 kHz | −24 dB | 1,209 Hz | −20.1 | −32.9 |
| EP 03 as delivered, all of it | | median −24 dB | 1,251 Hz | −21.1 | −29.2 |
| EP 02, Martin's lines | 15.8 kHz | about −9 dB | 1,799 Hz | −14.6 | −17.0 |
| EP 01, Martin's lines | 15.8 kHz | about −9 dB | 1,810 Hz | −14.3 | −18.4 |

(Bands in dB relative to the whole spectrum, speech frames only.)

- **The 44.1 kHz download fixes the muffled scenes.** Both takes reach
  15+ kHz and have the same "air" as the full-band EP 03 scenes (−24 dB).
  Scenes 1, 3 and 5 regenerated with exactly these settings will blend with
  the rest: no more change at 0:39, 1:14, 2:39, 4:22 and 5:38.
- **They do not reach EP 01/02.** The voice is still about 6 dB darker above
  8.5 kHz and the spectrum's center is lower (950–1,200 Hz against 1,800 Hz).
  These settings unify EP 03 within itself, not with the earlier episodes.
- Take B is closer to the rest of EP 03 (centroid, and 34 s like the
  delivered Scene 2, 35 s); take A is darker. Which one sounds better is
  Martin's call by ear.
- Loudness of the takes (−20.7 / −22.7 LUFS) does not matter: mastering
  brings each scene to −16 LUFS.

## Check before it goes on the site

```
node tools/podcast-audio-check.mjs assets/podcast/ep003-desktop-became-a-backend.mp3 assets/podcast/ep003-desktop-became-a-backend.chapters.json
```

It must print OK, with "air" in every chapter close to the others (and
ideally close to EP 01/02).

## Master v2 (2026-12-20): integrated

Scenes 1, 3 and 5 re-recorded with the tested settings (PVC, v4, s50, sim90,
44.1 kHz); scenes 2, 4 and 6–10 unchanged. Script text unchanged.

- `podcast-audio-check`: **OK**. Every chapter reaches 15.3–15.5 kHz, air
  −22 to −26 dB (median −24 dB), "Welcome" −34 dB (the old, unchanged Scene 2,
  within the limit). Loudness −16.3 LUFS, chapters −16.1 to −16.4, sample peak
  −1.7 dBFS. MP3 stereo 44.1 kHz 192 kbps, 771.9 s (12:52), 18,525,661 B.
- Transcript and captions: same words as v1, only the times moved; 132 cues,
  last one ends 1.2 s before the audio.
- On the site: MP3, VTT, transcript (headings normalized), `duration` 772,
  `h2` map moved to the new chapter starts (74, 171, 274, 362, 440, 513, 614),
  "Podcast 13 min" on the /insights/ cards. Feed: new length and duration.
- Still darker than EP 01/02 (air −24 vs. about −9 dB). Consistent within
  EP 03; accepted for this episode. Next episodes: check against EP 01/02
  before mastering.
