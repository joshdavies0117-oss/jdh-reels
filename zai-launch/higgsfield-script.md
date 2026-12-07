# Even Gogo: Higgsfield production script

**Project:** 30-second launch spot for Zimbabwe AI Institute.
**Tone:** lighthearted, in Econet blue.
**Status:** draft 3, 7 December 2026. Every line is now in English.

This is not official Econet material.
- The blue `#0057b8` and the gold `#f2b705` are approximations until the brand guide arrives.
- The Econet and Institute logos must come from the brand team. Don't generate them.

"Tokens" in this document means Higgsfield credits.

---

## 1. The script

| Time | Scene | Picture | Sound |
|---|---|---|---|
| 0:00–0:04 | **1. Is it on?** | Vertical selfie. Gogo holds the phone far too close, so all we see is one eye and half her glasses. | **GOGO:** "Hello? Hello! Is this the AI? Can you hear me?" |
| 0:04–0:13 | **2. Everyone has a question** | Four vertical clips pop in side by side. | **CONDUCTOR:** "Can it find me change for a ten?"<br>**TINASHE** (whispering): "Can it do my homework?"<br>**MUM** (off camera): "Absolutely not!"<br>**FARMER:** "Will it rain this week?" Thunder, then a downpour. He laughs.<br>**TAILOR:** "Can it measure you through the phone?" |
| 0:13–0:17 | **3. The wave** | Hundreds of phone-video faces. A blue stadium wave crosses them, and Gogo, in the centre, throws her arms up. | The beat drops, mbira into amapiano. Crowd cheers. |
| 0:17–0:22 | **4. Gogo teaches** | Gogo now holds the phone perfectly. Tinashe leans in to help, and she waves him off. | **GOGO:** "No, no. First, you greet it." (sweetly, to the phone) "Good morning, AI. How is your family?"<br>**TINASHE:** "Gogo…" |
| 0:22–0:26 | **5. The reveal** | The tiles fly in and stack like Great Zimbabwe stone into ZIMBABWE AI INSTITUTE. | Stone knocks, then a bass hit.<br>**TINASHE** (VO): "Zimbabwe AI Institute. Everyone's invited." |
| 0:26–0:30 | **6. The card** | Blue card: "This ad was 100% made with AI. Every face. Every voice. Even Gogo." Gogo reads it. Logo lockup. | **GOGO:** "Me? AI?" (beat) "Hmm. I still look good." She winks. |

**Optional swap:** the conductor's line can become "Can it tell me which kombi goes to Mbare?" Use it if the cash-shortage joke feels too pointed for the room.

---

## 2. Voices (generated)

**Model:** Seed Audio 1.5 (`seed_audio_1_5`), using a preset voice plus a `voice_style` accent prompt.

**Files:** `zai-launch/voices/`. Each job ID can go straight into Higgsfield as a media reference.

| # | Character | Line | Preset (voice_id) | Settings | Length | Job ID |
|---|---|---|---|---|---|---|
| 01 | Gogo | Hello? Hello! Is this the AI? Can you hear me? | Mabel `fa64fba4-ad02-405e-99d0-1f085d87c706` | default | 4.9 s | `a634c991-8491-45a9-930d-994316bf3fd1` |
| 02 | Conductor | Can it find me change for a ten? | Andre `f1e8226e-2248-4d5f-b43c-0a79e9949dbf` | default | 2.4 s | `a0945e10-4eee-4a67-b66d-d83289dc4d4e` |
| 03 | Tinashe | Can it do my homework? | Pixie `0178ef57-ada4-43d9-992b-8d9221045bb4` | pitch +2 | 1.6 s (file padded to 2.5 s) | `b7631d2d-1542-416f-8561-3d8730b31274` |
| 04 | Mum | Absolutely not! | Nadine `165d9309-bb17-56ff-964a-5d6a38dab92f` | default | 1.4 s | `742b64e1-2ec6-4394-b891-947b1f04fe54` |
| 05 | Farmer | Will it rain this week? | Desmond `563f728c-e249-5a85-97ab-8461e8c09da6` | default | 1.3 s (file padded to 2.5 s) | `82592ed7-43de-41ec-8359-afba50acb2cb` |
| 06 | Tailor | Can it measure you through the phone? | Soraya `5c1d2f7f-cdb4-5b1d-bca9-156439e3275e` | speech +25 | 2.7 s | `a6770459-df3f-4f6c-a1e9-fd847ad80aea` |
| 07 | Gogo | No, no. First, you greet it. Good morning, AI. How is your family? | Mabel | speech +10 | 5.4 s | `631298a4-cac3-4b3f-8eb1-ad3b1950cb36` |
| 08 | Tinashe | Gogo… | Pixie | pitch +2 | 2.4 s | `4a5ece4b-4b8c-4df4-9b82-fcf4731d66d6` |
| 09 | Tinashe (VO) | Zimbabwe AI Institute. Everyone's invited. | Pixie | pitch +2 | 1.9 s | `7dd7a79a-1f78-49b7-9e3f-b77aebacce11` |
| 10 | Gogo | Me? AI? … Hmm. I still look good. | Mabel | default | 3.0 s | `d977535e-6163-4e0d-8053-5726b1d526bd` |

### `voice_style` text (reuse for retakes)

- **Gogo:** "Elderly Zimbabwean grandmother, about 70, Southern African English accent. Warm, cheeky…"
  - Then add the line's mood:
    - Line 01: too loud, phone pressed to her face.
    - Line 07: bossy to her grandson, then sweet and respectful to the phone.
    - Line 10: surprised, pause, then smug.
- **Tinashe:** "Nine-year-old Zimbabwean boy, Southern African English accent."
  - Add the line's mood: whispering, an exasperated groan, or a proud announcement.
- **Mum:** "Zimbabwean mother in her late thirties, Southern African English accent. Sharp, instant, firm but funny, calling from the next room."
- **Conductor:** "Zimbabwean minibus conductor in his twenties, Southern African English accent. Fast, cheeky street hustle energy, shouting over traffic with a grin."
- **Farmer:** "Zimbabwean farmer, about 60, Southern African English accent. Hopeful, gentle, slightly gravelly, looking up at the sky."
- **Tailor:** "Zimbabwean woman tailor, about 40, Southern African English accent. Quick, playful and curious, a raised-eyebrow tone. Delivered briskly in one breath."

### Voice notes

- **Listen before approving.** Presets were chosen by name and gender only, because Higgsfield lists no accents.
- **If a voice comes out American or British,** there are two fixes:
  - Retake with a different preset and the same `voice_style`.
  - Or use `seed_audio` (1.0) with the character's portrait as `image_references`, so the voice is built from the face. That costs about 0.4 credits a line.
- **Presets to avoid:** Naomi and Onyx failed on Seed Audio 1.5.
- **Tighten pauses in the edit** to about 0.2 s. With that, line 01 fits 4 s and line 07 fits 5 s.
  - Exception: keep a 0.4 s pause after Gogo's "Me? AI?", because that pause is the joke.
- **Lines that need lip-sync:** 01, 02, 03, 05, 06, 07 and 10.
- **Lines laid in the edit over picture:** 04 (off camera), 08 (a groan over his eye-roll) and 09 (voice-over).
- **Lines 03 and 05 are padded with silence** because MAGI-2 rejects audio references shorter than 2 s.
  - Upload the padded MP3s with `media_upload` and use those IDs, not the job IDs.

---

## 3. Build order

Higgsfield runs **3 jobs at a time** on this account, so submit in threes.

1. Cast portraits. Pick one per character.
2. Character sheets for Gogo and Tinashe, who appear in several shots.
3. Keyframes: the scenes, the crowd plate, the title frame and the end-card text.
4. Dialogue clips on MAGI-2, using image references plus voice references.
5. Hero clips on Seedance 2.5. Make 480p drafts first, then finalize the best take at 1080p.
6. Music and sound effects.
7. The edit:
   - A 16:9 master.
   - The vertical clips framed as phones.
   - The card text overlaid.
   - The real logo lockup.

---

## 4. Cast portraits

**Settings:** `model: soul_2`, `aspect_ratio: 3:4`, `quality: 2k`, `count: 3`

| Character | Prompt |
|---|---|
| **Gogo** | Photoreal portrait of a Zimbabwean grandmother about 70, warm dark brown skin, deep laugh lines, bright yellow headwrap, reading glasses on a beaded cord, colourful print blouse, mischievous half-smile, sitting on a Harare veranda, soft afternoon light, natural skin texture, shot on a phone. |
| **Tinashe** | Photoreal portrait of a Zimbabwean boy about nine, gap-toothed grin, short hair, royal-blue school jersey over a white collared shirt, bright curious eyes, at a kitchen table at home, warm evening light, natural, shot on a phone. |
| **Conductor** | Photoreal portrait of a Zimbabwean minibus conductor in his twenties, backwards cap, bright T-shirt, cheeky grin, folded banknotes between his fingers, at a busy Harare rank, midday sun, shot on a phone. |
| **Farmer** | Photoreal portrait of a Zimbabwean farmer about 60, wide straw hat, faded work shirt, kind weathered face, standing in a green maize field, soft overcast light, shot on a phone. |
| **Tailor** | Photoreal portrait of a Zimbabwean woman tailor about 40, tape measure round her neck, patterned headscarf, confident amused expression, in a Mbare market stall full of bright fabric bolts, warm daylight, shot on a phone. |
| **Mum** | No portrait. Only her hand appears, in shot 2b. |

### Character sheets (Gogo and Tinashe)

**Settings:** `model: seedream_5_5`, `aspect_ratio: 16:9`, `resolution: 2k`. The media is the chosen portrait as `image_references`.

> Character sheet of this exact person: front, three-quarter and profile head shots, one full-body shot, and three expressions. Same face, same outfit, plain light grey background, even studio light, photoreal.

- **Gogo's expressions:** shouting at a phone, a sweet polite smile, a slow wink.
- **Tinashe's expressions:** whispering, an eye-roll with a facepalm, a proud grin.

---

## 5. Keyframes

**Settings:**
- `model: gpt_image_2_6` (Higgsfield's default image model), `resolution: 2k`.
- `quality: medium`, or `high` for the frames with text.
- `image_references`: the character's sheet or portrait.

**Vertical keyframes** (`aspect_ratio: 9:16`)

| ID | Prompt |
|---|---|
| K1 | Vertical front-camera selfie, extreme close-up: the grandmother from the reference holds the phone far too close, one eye and half her reading glasses fill the frame, edge of her yellow headwrap visible, Harare veranda behind, warm afternoon light, phone-camera look. |
| K2 | Vertical phone photo: the conductor from the reference leans out of the open door of a white minibus at a busy Harare rank, waving a folded banknote, midday sun. |
| K3 | Vertical phone photo: the boy from the reference at a kitchen table with an open exercise book, leaning close to the phone, warm evening light. |
| K4 | Vertical phone photo: the farmer from the reference in a green maize field, dark storm clouds gathering, looking up hopefully. |
| K5 | Vertical phone photo: the tailor from the reference in a busy Mbare market stall with bright fabric bolts and a sewing machine, tape measure round her neck. |

**Horizontal keyframes** (`aspect_ratio: 16:9`)

| ID | Prompt |
|---|---|
| K6 | Grid of about 200 small vertical phone-video tiles, each a different smiling Zimbabwean face, all ages from children to grandparents, varied home and street settings; the grandmother from the reference in a bright yellow headwrap in the centre tile, slightly larger. Thin white gaps between tiles, bright and clean. |
| K7 | Sunny Harare veranda: the grandmother from the first reference holds a phone at arm's length, her grandson from the second reference leans in beside her, warm light, shallow depth of field. |
| K8a | Dozens of small phone-video tiles of smiling faces flying through the air towards the centre, deep blue (#0057b8) background, motion blur. |
| K8b (`quality: high`) | Title frame. The words ZIMBABWE AI INSTITUTE, exactly this spelling, in bold white geometric sans-serif, centred on two lines, built from stacked rectangular tiles with a faint dry-stone texture like the walls of Great Zimbabwe, on deep blue (#0057b8). A thin gold (#f2b705) line under the words. Empty space in the bottom-right corner for a partner logo. No other text. |
| K9 | Close-up: the grandmother from the reference on the right third of frame, plain deep blue (#0057b8) studio background filling the left two-thirds, warm key light. |
| K10 (`quality: high`, `background: transparent`) | Text only, on a transparent background, left-aligned, white bold sans-serif, three lines: "This ad was 100% made with AI." / "Every face. Every voice." / "Even Gogo." with "Even Gogo." in gold (#f2b705). Exact spelling, nothing else. |

---

## 6. Video shots

### How the shots are set up

- **MAGI-2 dialogue shots** take `image_references` (sheet + keyframe) plus `audio_references` (the voice line).
  - MAGI-2 can't combine a `start_image` with references, so the keyframe goes in as a reference, not as a first frame.
  - Generate 4 s even where only 2 s plays, then cut the best 2 s.
- **Seedance hero shots** use `draft: true` first, at 480p and 3 credits/s.
  - Finalize the take you like with `draft_job_id` at `resolution: 1080p`.

### V1: Is it on? (0:00–0:04)

**Settings:** `model: magi_2`, `aspect_ratio: 9:16`, `duration: 4`, `resolution: 1080p`, `generate_audio: true`

**Media:**
- `image_references`: Gogo sheet, K1
- `audio_references`: voice 01

> Vertical front-camera selfie video. A Zimbabwean grandmother about 70, bright yellow headwrap, reading glasses on a beaded cord, holds the phone far too close: only one eye and half her glasses fill the frame. She speaks the line in the reference audio with exact lip-sync, loudly, then pulls the phone back a little, squints at the screen and taps it twice. Wide-lens distortion, handheld wobble, warm afternoon light on a Harare veranda, slight phone grain. Comedic and natural, like a real family video.

### V2: Conductor (plays 0:04–0:06)

**Settings:** `model: magi_2`, `aspect_ratio: 9:16`, `duration: 4`, `resolution: 1080p`

**Media:**
- `image_references`: Conductor portrait, K2
- `audio_references`: voice 02

> Vertical handheld phone video at a busy Harare minibus rank, midday sun. A Zimbabwean kombi conductor in his twenties, backwards cap, bright T-shirt, leans out of the open door of a white minibus, waves a folded banknote at the camera with a cheeky grin and says the line in the reference audio with exact lip-sync. Traffic and people blur behind him. Fast, energetic, natural phone footage.

### V3: Tinashe, and Mum's hand (plays 0:06–0:09)

**Settings:** `model: magi_2`, `aspect_ratio: 9:16`, `duration: 4`, `resolution: 1080p`

**Media:**
- `image_references`: Tinashe sheet, K3
- `audio_references`: voice 03 (padded upload)

Mum's line 04 is laid in the edit, on the book slam.

> Vertical phone video at a kitchen table in the evening, warm light. A nine-year-old Zimbabwean boy in a blue school jersey, gap-toothed, leans close to the phone and whispers the line in the reference audio with exact lip-sync, glancing sideways to check nobody is watching. In the last second a woman's hand slides in from the left and firmly closes his exercise book; he freezes, eyes wide. Handheld, natural, comedic.

### V4: Farmer (plays 0:09–0:11)

**Settings:** `model: magi_2`, `aspect_ratio: 9:16`, `duration: 4`, `resolution: 1080p`

**Media:**
- `image_references`: Farmer portrait, K4
- `audio_references`: voice 05 (padded upload)

> Vertical phone video in a green maize field under a darkening sky. A Zimbabwean farmer about 60 in a wide straw hat looks hopefully up at the clouds, then at the phone, and says the line in the reference audio with exact lip-sync. A flash of lightning, then a sudden heavy downpour drenches him; he throws his arms wide and bursts out laughing. Handheld, natural phone footage.

### V5: Tailor (plays 0:11–0:13)

**Settings:** `model: magi_2`, `aspect_ratio: 9:16`, `duration: 4`, `resolution: 1080p`

**Media:**
- `image_references`: Tailor portrait, K5
- `audio_references`: voice 06

> Vertical phone video in a busy Mbare market tailoring stall full of bright fabric bolts, a sewing machine behind her. A Zimbabwean woman tailor about 40, tape measure round her neck, stretches the tape right up to the camera lens as if measuring the viewer, raises an eyebrow and says the line in the reference audio with exact lip-sync. Warm daylight, handheld, playful.

### V6: The wave (0:13–0:17), hero shot

**Settings:**
- `model: seedance_2_5`, `mode: omni_reference`, `aspect_ratio: 16:9`, `duration: 4`, `generate_audio: false`
- Run as `draft: true`, then finalize at `resolution: 1080p`.

**Media:**
- `start_image`: K6
- `image_references`: Gogo sheet

> A huge grid of hundreds of small phone-video tiles, each a different smiling Zimbabwean face, every age. A stadium wave sweeps across the grid from left to right: each tile rises, flashes bright blue (#0057b8) with a gold spark, and the person in it throws their arms up. At the centre, the grandmother in the bright yellow headwrap cheers hardest as the wave passes through her. Slow push-in, joyful, energetic, clean and bright.

### V7: Gogo teaches (0:17–0:22)

**Settings:** `model: magi_2`, `aspect_ratio: 16:9`, `duration: 5`, `resolution: 1080p`

**Media:**
- `image_references`: Gogo sheet, Tinashe sheet, K7
- `audio_references`: voice 07

Tinashe's groan, line 08, is laid in the edit over his eye-roll.

> Medium two-shot on a sunny Harare veranda. The grandmother in the bright yellow headwrap holds the phone at a perfect distance. Her nine-year-old grandson in a blue school jersey leans in to help; she waves him off with one finger and speaks the first sentence of the reference audio to him, then turns to the phone with a small respectful nod and speaks the rest sweetly, exact lip-sync on her only. The boy stays silent; in the last second he rolls his eyes and drops his forehead into his hand. Warm light, shallow depth of field, handheld.

### V8: The reveal (0:22–0:26), hero shot

**Settings:**
- `model: seedance_2_5`, `mode: omni_reference`, `aspect_ratio: 16:9`, `duration: 4`, `generate_audio: false`
- Run as `draft: true`, then finalize at `resolution: 1080p`.

**Media:**
- `start_image`: K8a
- `end_image`: K8b

Tinashe's voice-over, line 09, is laid in the edit.

> The phone-video tiles fly inward and stack one by one into curved courses like the dry-stone walls of Great Zimbabwe, each landing with weight. The wall settles and resolves into the end frame: the words ZIMBABWE AI INSTITUTE in white on deep blue. Smooth, heavy, satisfying motion, slight camera pull-back, the last half-second holds still.

### V9: The card (0:26–0:30)

**Settings:** `model: magi_2`, `aspect_ratio: 16:9`, `duration: 4`, `resolution: 1080p`

**Media:**
- `image_references`: Gogo sheet, K9
- `audio_references`: voice 10

K10's text goes over the blue space on the left in the edit, and the real logo lockup goes bottom right.

> Close-up of the grandmother in the bright yellow headwrap on the right of frame, deep blue (#0057b8) empty space on the left. She reads something off-screen, looks genuinely surprised and points at herself as she says the first words of the reference audio with exact lip-sync, pauses, checks her reflection in her phone screen, adjusts her glasses, says the rest, then gives the camera a slow, confident wink. Warm, polished, comedic.

---

## 7. Music and sound effects

### Music

**Settings:** `model: elevenlabs_music_v2_5`, `duration: 30`, `force_instrumental: true`, two variations.

> 30-second lighthearted ad bed, about 112 BPM. 0–13 s: playful solo mbira riff with a light shaker. 13 s: an amapiano log-drum groove and bass drop in, big and joyful. 17 s: pulls back to mbira only, soft. 22 s: a build with rising shaker into a deep bass hit at 22.5 s. 26–29 s: near silence. Final second: a warm mbira button ending.

### Sound effects

**Settings:** `model: mirelo_text_to_audio`

| Effect | Duration | Where |
|---|---|---|
| Phone fumbled and tapped close to the mic | 2 s | Scene 1 |
| Thunder crack, then sudden heavy rain | 3 s | Farmer |
| Big crowd cheer, joyful whoops | 3 s | Wave |
| Heavy stone blocks landing one after another, dry knocks | 3 s | Reveal |
| Deep cinematic bass hit with short tail | 2 s | Reveal |
| Soft whoosh | 1 s | Clips popping in |

---

## 8. Cost in credits

### Starting point

- **Balance before voicing:** 493.5 credits.
- **The 10 voice lines, plus 2 retimed retakes,** cost 2.8 credits.
- **Balance now:** 490.7 credits.

### Unit prices quoted today

| Item | Credits |
|---|---|
| Seedance 2.5 | 3/s draft 480p · 7/s 720p · 16/s 1080p · 28/s 4K |
| MAGI-2, 1080p | 2.5/s |
| Soul 2.0 portrait | 1 (0.12 exact) |
| Seedream 5.5 character sheet | 1.5 |
| GPT Image 2.6 at 2k | 1.75 medium · 2 high |
| Seed Audio line | 0.08–0.4, depending on length |
| ElevenLabs Music, 30 s | 4.36 |
| Mirelo sound effects | 0.25/s |

### Recommended plan

Dialogue on MAGI-2, the two hero shots on Seedance. **This fits your balance.**

| Item | Quantity | Each | Credits |
|---|---|---|---|
| Cast portraits | 15 | 1 | 15 |
| Character sheets (2 tries each) | 4 | 1.5 | 6 |
| Scene keyframes K1–K9 (2 tries each) | 18 | 1.75 | 31.5 |
| Title frame and end-card text (2 tries each) | 4 | 2 | 8 |
| Dialogue clips V1–V5, V7, V9: 29 s, 2 takes, MAGI-2 1080p | 58 s | 2.5/s | 145 |
| Wave V6: 2 drafts plus a 1080p final, 4 s | — | — | 88 |
| Reveal V8: 2 drafts plus a 1080p final, 4 s | — | — | 88 |
| Voice retakes (allowance) | 20 | 0.4 | 8 |
| Music, 2 variations | 2 | 4.36 | 8.7 |
| Sound effects, 6 effects × 2 takes | 28 s | 0.25/s | 7 |
| **Total** | | | **about 405** |

That leaves about 85 credits spare for extra retakes.

### Other plans

- **Lowest cost: about 295 credits.** Every shot on MAGI-2 1080p with 2 takes, which is 37 s × 2 × 2.5 = 185 credits of video.
- **Top quality: about 815 credits.** Every shot on Seedance 2.5 1080p, with one draft plus a final each, which is 37 × 3 + 37 × 16 = 703 credits of video. This needs about 330 more credits.

### Not priced yet

- **Sync Lipsync 3** (`sync_so`), if any clip's lips drift. It can only be priced once that clip exists.
- **4K upscale** (`upscale_video`) for the big screen. 1080p is standard for auditorium projection.

---

## 9. Watch-outs

- **Accents.** Approve the voices before any video. Every dialogue clip is built on them.
- **Text in video.** Video models misspell words, which is why:
  - The exact wordmark lives in the K8b image, which Seedance uses as its end frame.
  - The card text is the K10 image, overlaid in the edit.
  - Neither is typed into a video prompt.
- **The "100% made with AI" claim** holds if every face, voice, shot, music cue and sound effect comes from these generations.
  - The logo lockup and the edit itself are not generated.
  - The card says "Every face. Every voice.", which stays true either way.
- **Laughs need room.** At 30 s there is no slack. If the room laughs over Gogo's greeting, the reveal's music hit covers the step-on.
