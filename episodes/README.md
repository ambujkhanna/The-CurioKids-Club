# The CurioKids Club: episodes

One folder per episode: `episodes/<id>-<slug>/episode.json`. Each day the automation publishes the next ready episode not yet uploaded, using the stable mixed order in `queue_order.json`. The same order is used by the weekly art planner. The topic plan is in `TOPICS.md` and the live pending list is in `QUEUE.md`.

Before you push new episodes, check them:

```bash
python pipeline/validate_episode.py episodes/*/episode.json
```

## Cast (pick per topic)

| Code | Who | Voice | Typical role |
|---|---|---|---|
| `LEO` | little brother, about 6–7 | young, pitched-up voice | asks "why?", reacts, sums up |
| `MIA` | big sister, about 14 | friendly, clear | explains, recites poems |
| `DAD` | dad | warm | sometimes explains everyday science |

- `"cast": ["LEO", "MIA"]`: the default. The **first** name stands on the left and asks; the second stands on the right and explains.
- `"cast": ["LEO", "DAD"]`: use for about 1 in 6 explainers (kitchen and everyday science).
- `"cast": ["MIA"]`: solo. Mia talks to the viewer (good for poems). Poems can also be `["LEO", "MIA"]`, taking turns with the verses.

## Format

```json
{
  "id": "ep002", "slug": "why-cats-purr", "status": "ready",
  "title": "Why Do Cats Purr? 🐱 Fun Facts for Kids",
  "cover_text": "PURRR?",
  "description": "First line = the hook ...\n\nThe CurioKids Club: short, curious answers to kids' big questions. Subscribe: https://www.youtube.com/@CurioKidsClub",
  "hashtags": ["#KidsLearning", "#FunFacts", "#Shorts"],
  "tags": ["cat facts for kids", "..."],
  "cast": ["LEO", "MIA"],
  "loop_card": {"text": "Why do cats purr?", "cue": "next", "left": "🐱", "right": "❓"},
  "lines": [
    {"who": "LEO", "text": "Hook question?", "board": {"type": "title", "left": {"icon": "🐱", "label": "Cat"}, "right": {"icon": "🔊", "label": "Purr?"}, "mid": "?"}},
    {"who": "MIA", "text": "Answer with a keyword.", "punch": "keyword", "board": {"type": "big", "icon": "💡", "text": "Key idea", "cue": "keyword"}},
    {"who": "MIA", "text": "... Ask a grown-up to subscribe to The Curio Kids Club for more wonders! And next time someone asks... hook question?"}
  ]
}
```

- `board` starts a new whiteboard scene. It stays until the next line that has one. Line 0 must have one.
- `cue` is a word **from that same line**. The item pops in when that word is spoken. Matching is by word start, so the cue `hear` matches "hearts".
- `punch` is a word from the line that gets a quick camera zoom. Use about 1–3 per episode.
- `icon` is **one emoji** (🐙 ❤️ 🌧️ 🦷 🪐 …). The old named icons (bulb, check, x, sun, eye, brain, globe, book …) still work.
- `loop_card` is shown at the end, when its `cue` word ("next") is spoken in the last line.

### Scene types (keep text SHORT: it is shown big so it's readable on a phone)

Board text is drawn very large (50–90 px) and shrinks or wraps automatically if it's too long. **Fewer words = bigger and easier to read.**
Aim for 1–4 words per label and up to about 5 words for `big` text. Poems show **one verse line at a time** (karaoke style).

| type | fields |
|---|---|
| `title` | `left`/`right`: `{icon, label ≤ 14 chars}`, `mid` (default "?"), optional `subtitle` |
| `big` | `icon`, `text` ≤ 28 chars, `cue`, optional `sub` ≤ 30 chars + `sub_cue` |
| `gallery` | `title` ≤ 24, `items`: up to 6 × `{icon, label ≤ 16, cue}`. A picture grid, good for body parts, planets, animals |
| `poem` | `title` ≤ 24, `icon`, `lines`: up to 4 × `{text ≤ 34, icon, cue}`. Verse lines appear one by one |
| `steps` | `title`, `items`: up to 5 × `{label ≤ 30, icon, cue}` |
| `compare` | `left`/`right`: `{label ≤ 12, items: up to 4 × {text ≤ 16, icon, cue}}` |
| `checklist` | `title`, `icon`, `items`: up to 4 × `{text ≤ 26, icon, cue, ok: true/false}` |
| `summary` | `rows`: up to 4 × `{text ≤ 26, icon, cue}` |

### Animated diagrams (use them whenever the topic shows a process; they make the video much clearer)

| type | what it shows | fields |
|---|---|---|
| `body` | friendly kid-body outline; organs; **animated flow** | `title`, `show`: list from heart, lungs, brain, stomach, bones, eyes, ears, muscles; `flow`: `blood` (red out from the heart / blue back), `nerves` (sparks from the brain to hands and feet), `air` (in and out of the lungs), `food` (mouth → stomach); `cue`: the word when the flow starts; `labels`: up to 4 × `{text ≤ 12, at: body part, cue}` (parts: brain, head, eyes, ears, nose, mouth, lungs, heart, stomach, arm, hand, leg, foot, muscles, skin, bones) |
| `cycle` | 3–6 steps in an oval with arrows; a glowing dot keeps going round | `title`, `center` (emoji, optional), `items`: `{icon, label ≤ 14, cue}`. Water cycle, life cycles, seasons, plant growth |
| `journey` | 2–5 stops on a dotted road; a traveller emoji moves to each stop as it is spoken | `title`, `traveler` (emoji), `items`: `{icon, label ≤ 14, cue}`. Sound to the ear, light to the eye, nectar → honey, food → energy |
| `orbit` | the Sun (or any `center`) with 1–4 things circling it | `title`, `center`, `items`: `{icon, label ≤ 10, cue}`. Planets, Moon around Earth, seasons (Earth around the Sun). Not for day and night: that comes from Earth spinning |

The camera automatically stays on the stage while a diagram is showing. Use at most 2 diagrams per episode, and keep the other scenes as they are.

## Writing rules

- **Audience:** ages 4–9 (parents watch too). Use short sentences and everyday words, one idea per line.
- **Length:** 11–14 lines, about 45–90 seconds with the expressive voices (Hindi versions run longer). QC accepts 20–180 s. Each spoken line is 230 characters at most.
- **Hook:** line 0 is the question, said by the asker in under 3 seconds.
- **Ending:** the last line is always "… Ask a grown-up to subscribe to The Curio Kids Club for more wonders! And next time someone asks… \<the hook again\>?" (the Subscribe / Like / Share end card pops up on "subscribe")
- **Facts:** only well-established facts.
  - If scientists aren't sure (yawning, zebra stripes), say "scientists think …".
  - Never invent numbers or sources. Use a round number only when it is well known, and say "about".
- **Safety:**
  - Nothing scary, gross or unsafe.
  - No experiments with fire, heat, knives or electricity. Any safe at-home idea says "ask a grown-up".
  - No medical advice beyond general healthy habits.
- **No:**
  - brands, real people, or copyrighted songs or characters
  - "comment below" on its own (use the topic-ask line instead: the channel is "not made for kids", so comments are on; see "Ask for the next topic")
  - begging for likes
  - more than one Subscribe ask
- **Pronunciation:** in spoken `text`, write the channel name as "The Curio Kids Club" (two words, so it is said clearly). Captions show it as "CurioKids".
- **Poems:** must be **original**, with simple rhyming couplets and a steady beat. Don't use well-known nursery rhymes.

## Animated scenes (since 2026-11-21)

**Whenever a line explains change, a process, a journey or a cycle, use an animated scene** (`lifecycle`, `transform`, `flow`, `water_cycle`, `plant_growth`) instead of a static list. Static boards are for facts, tips and rules. Aim for 1–3 scenes per Short, with short labels and plenty of space. Examples and rules: `docs/ANIMATED_SCENES.md`. Every icon is drawn as a 3D icon automatically.

## Posting order: mixed, deterministic queue (2026-12-24)

The main English/Hindi/Spanish Shorts queue uses `pipeline/episode_queue.py` and the seed in `episodes/queue_order.json`. Episodes are ordered by a stable FNV-1a rank of `seed:id`, so the sequence is shuffled but reproducible. Existing and new topics are mixed rather than released in ID blocks. Newly added ready episodes automatically receive a position in the same sequence without changing the seed. The weekly art planner imports the same sorter, so it prepares pictures for the actual upcoming queue. Uploaded status is still tracked independently in `state.json` for each language. Legacy per-episode `order` values no longer override the main queue when the seed file exists; category and long-form queues keep their existing order. To deliberately reshuffle, run `python pipeline/shuffle_episode_queue.py --seed NEW_SEED` and review the updated `QUEUE.md` before committing.

## Ask for the next topic (since 2026-11-21)

Every new episode has one line just **before** the final subscribe line asking viewers to drop a topic in the comment section, e.g.

    LEO: What should we explore next? Ask a grown-up to drop a topic in the comment section!

No board on that line. The end card also shows a "Drop a topic in the comments!" bubble automatically.

## Background picture and picture boards (since 2026-11-21)

Every episode has a `"backdrop"` field naming its HD background (garden, playroom, space, night_sky, earth, bathroom, kitchen, ocean, river_valley, reading_nook, windy_hills; `"none"` = the drawn playroom). New episodes: pick the one that fits the topic, or leave it out and it is chosen from the title. A `"picture"` board shows an HD close-up (sprout, waterdrop, earth, soil_layers, desert, teeth, moon_day, waves) with a caption: `{"type": "picture", "art": "teeth", "caption": "About 2 minutes", "cue": "two", "icon": "⏱️"}`. Details: `docs/HD_ART.md`.

## Realistic house icons (since 2026-11-21)

Many emoji now draw as our own realistic 3D icon automatically (curated: weather and symbols stay emoji). Science pictures with no emoji can be used by name, e.g. `"icon": "w_heart_model"`, `"w_soil_block"`, `"w_ai_chip"`; force our version of an emoji with `"house:🦷"`-style names. Full list and rules: `docs/ANIMATED_SCENES.md` → Icons.

## Real photos and NASA clips: limited exceptions

The channel defaults to `STOCK=off` because general stock photos looked pasted-in next to the cartoon world. Explicitly pinned, reviewed historical portraits are now allowed on `photo` boards even with stock search disabled. Each portrait must include a fixed source URL, creator, licence, landing page and visible name caption. The renderer does not search for substitute faces if a pinned portrait fails. Use `picture` boards (our clay-style art) for ordinary educational objects and scenes.
