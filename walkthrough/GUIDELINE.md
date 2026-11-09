# 30-second walkthrough: Higgsfield guideline

Status: **prep only, 0 credits spent.** Fill in every `[[ ]]` field, drop the
Sketcher renders into `refs/`, then follow the run sheet at the bottom.

| | |
|---|---|
| Higgsfield project | `JDH Walkthrough 30s (Sketcher)` |
| project_id / folder_id | `a55e6021-084f-4cf0-a7c4-0dc1ef33b932` (same id for both) |
| Workspace | private, `51c43f59-0472-48de-8cf1-8a9d81cebb28` |
| Balance at prep | 200.5 credits (Basic plan) |
| Model | **Kling 3.0 Pro** (`kling3_0`, `mode: pro`), start + end frame |
| Format | 9:16 vertical, 6 shots × 5 s = 30 s, generated silent |

---

## 1. How it works

Each 5-second shot is generated from **two Sketcher renders**: a start frame
and an end frame. Kling only animates the camera move between them, so walls,
furniture and materials stay the way they are in the design file.

The **end frame of one shot is the start frame of the next**, so the six clips
join into one continuous move. Six shots need **7 renders: R0 to R6**.

```
R0 ──shot1── R1 ──shot2── R2 ──shot3── R3 ──shot4── R4 ──shot5── R5 ──shot6── R6
```

## 2. Project brief (fill in)

| Field | Value |
|---|---|
| Project / property name | [[ ]] |
| Client | [[ ]] |
| Location (city/area) | [[ ]] |
| Building type | [[ house / apartment / office / shop / ... ]] |
| Look | [[ photoreal render ]] or [[ keep Sketcher sketch style ]] |
| Time of day / light | [[ e.g. late-afternoon warm sun, soft interior lights on ]] |
| Key materials | [[ e.g. oak floors, white plaster, black steel windows ]] |
| The one thing to show off | [[ e.g. double-volume living room, pool view ]] |
| End-card text / CTA | [[ e.g. "Book a viewing: WhatsApp +263 ..." ]] |
| Music | [[ track / mood, added in assembly ]] |
| Aspect ratio | 9:16 (Reels). Switch every shot to `16:9` for YouTube or a website. |

## 3. Reference image spec (Sketcher export)

Export all 7 renders with the **same settings** so that motion between them stays smooth:

- **Size:** 1080 × 1920 PNG (9:16). Use 1920 × 1080 if you switch to 16:9.
- **Camera:** eye level, 1.5–1.6 m. Same field of view on every render (about 24 mm equivalent).
- **Spacing:** consecutive renders 2–4 m apart, with a turn of 45° or less. If they are further apart, Kling has to invent the space in between and it will drift from the design.
- **Same** render style, sun position, sky, exposure and interior lighting on all 7.
- **Hide** section planes, axes, guides, dimensions, labels, watermarks and UI.
- No people in the renders.
- File names: `refs/R0.png` … `refs/R6.png` (see `refs/README.md`).

If the Sketcher output is flat or line-art and you want a photoreal result,
that is an extra image-to-image pass before animation. It costs credits, so
decide on it before the run.

## 4. Shot list (30 s)

Swap rooms to match the actual plan. Keep 6 shots at 5 s each.

| # | Time | Frames | Space | Camera move | Purpose |
|---|---|---|---|---|---|
| 1 | 0–5 s | R0 → R1 | [[ exterior / approach ]] | slow push-in toward entrance | hook: show the whole building |
| 2 | 5–10 s | R1 → R2 | [[ entrance → foyer ]] | walk forward through the door | arrive inside |
| 3 | 10–15 s | R2 → R3 | [[ living area ]] | forward glide with a gentle pan | main space |
| 4 | 15–20 s | R3 → R4 | [[ kitchen / dining ]] | lateral track along the counter | detail and materials |
| 5 | 20–25 s | R4 → R5 | [[ bedroom / feature room ]] | slow arc around the focal point | second key space |
| 6 | 25–30 s | R5 → R6 | [[ hero view: balcony / garden / overview ]] | slow pull-back or rise, then hold | finale. Leave clear space at top or bottom for the end card |

## 5. Prompt templates

### 5a. Global style block (pasted into every shot)

```
Continuous single take, smooth gimbal camera at eye level, constant slow walking
speed, no cuts, no camera shake. Architecture, layout, furniture, materials and
colours exactly match the start and end frames; nothing added, removed or
reshaped. Empty space, no people, no text. [[LOOK]] architectural visualisation,
[[TIME OF DAY / LIGHT]], [[KEY MATERIALS]], 24mm lens, crisp straight vertical lines.
```

### 5b. Per-shot prompt

```
[[CAMERA MOVE]] [[through / into / around]] the [[SPACE]], moving from the start
frame view to the end frame view, [[ONE DETAIL TO NOTICE, e.g. light falling
across the oak floor]]. + GLOBAL STYLE BLOCK
```

### 5c. Shot 1 filled in as an example (replace with the real details)

```
Slow push-in along the front path toward the entrance of a two-storey modern
house, moving from the start frame view to the end frame view, late sun catching
the white plaster facade. Continuous single take, smooth gimbal camera at eye
level, constant slow walking speed, no cuts, no camera shake. Architecture,
layout, furniture, materials and colours exactly match the start and end frames;
nothing added, removed or reshaped. Empty space, no people, no text. Photoreal
architectural visualisation, warm late-afternoon light, white plaster, oak and
black steel, 24mm lens, crisp straight vertical lines.
```

### Prompt rules

- Use **one camera move per shot**. Combining moves, such as "push in then orbit", makes the motion unstable.
- Describe motion only. The frames already show what the space looks like, so restating the layout invites the model to change it.
- Do not ask for on-screen text. Add the logo, CTA and captions in assembly, because AI-generated text comes out garbled.
- Keep `sound: off`. Add music in assembly so that the track runs continuously across cuts.

## 6. Higgsfield call per shot

`shots.json` holds all six of these, ready to fill in.

```json
{
  "model": "kling3_0",
  "mode": "pro",
  "duration": 5,
  "sound": "off",
  "aspect_ratio": "9:16",
  "folder_id": "a55e6021-084f-4cf0-a7c4-0dc1ef33b932",
  "medias": [
    { "role": "start_image", "value": "<media_id of R0>" },
    { "role": "end_image",   "value": "<media_id of R1>" }
  ],
  "prompt": "<per-shot prompt + global style block>"
}
```

## 7. Credit budget (prices checked 9 Nov 2026, nothing submitted)

| Option | Cost | Verdict |
|---|---|---|
| Kling 3.0 **Pro**, 5 s, silent | 8.75 / shot, **52.5 for all 6** | **Use this** |
| Kling 3.0 Std, 5 s, silent | 7.5 / shot, 45 for all 6 | Fallback if credits are short |
| Kling 3.0 Turbo | 7.5 / shot | Start frame only, no end-frame lock. Not suitable |
| Seedance 2.5, one 15 s clip, 720p | 105 per 15 s, so **210 for 30 s** | More than the 200.5 balance. Not suitable |

Budget **52.5** for the first pass plus about **50** for retakes, about **105 in total**.
That leaves roughly 95 of the 200.5 balance. These quotes were taken without
images attached, so run `get_cost: true` again with the real media before
generating.

## 8. Run sheet for this afternoon

1. **Export** R0–R6 from Sketcher to `walkthrough/refs/` following the spec in section 3.
2. **Fill in** the brief (section 2), the shot list (section 4) and the `[[ ]]` fields in `shots.json`.
3. **Upload** the 7 renders to Higgsfield. Uploads are free. Write each `media_id` into `shots.json`.
4. **Check the price** with `get_cost: true` and the real media, and confirm it is about 8.75 per shot.
5. **Test with shot 1 only** (8.75 credits). Check that the geometry holds, the camera is smooth and nothing has been invented. Adjust the prompt or the renders if needed.
6. **Generate shots 2–6** in one batch into the project folder (about 44 credits).
7. **Retake** any shot that warps. Usually the fix is a smaller distance between its two renders, not a longer prompt.
8. **Download** the clips to `walkthrough/clips/01.mp4` … `06.mp4`.
9. **Assemble:** `./walkthrough/assemble.sh` joins the clips, adds the music and writes `walkthrough/out/walkthrough_30s.mp4`.
10. Add the end card and logo in your editor, export, then add the reel to `queue.json`.
