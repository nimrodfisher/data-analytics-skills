# Phase 2: Story

The arc mirrors Spotify Wrapped: **hook → how we talked → what we talked about → the people → beyond the chat → see you next year.** One idea per scene, 3.5–6.5 s each, 60–75 s total.

## Scene catalog (order as built)

| Scene | Spotify equivalent | Shown when | Caption source |
|---|---|---|---|
| intro | Your Wrapped is here | always | `community`, `title_word`, `period_label`, logo |
| questions | Minutes listened | always | `questions_pct` |
| months | Listening by month | ≥ 2 months | auto title, or `captions.months` |
| clock | Listening time of day | always | auto by hour, or `captions.peak_hour` |
| days | — | always | auto; a busy weekend day gets "Weekend? What weekend?" |
| topics | Top artists | any topic matched | `topics_pct` top 5 |
| shift | Top artist changed | `topic_shift` present | auto + optional `captions.shift_line` |
| debate | — | `captions.debate` set | human-written |
| peak | Top day | always | % + `captions.busiest_day` (human-written) |
| voices | — | always | `one_message_pct` + `captions.voices_line` |
| emoji | — | an emoji exists | `top_emoji` + `captions.emoji_line` |
| events | — | `events` set | headline + speaker photos |
| meetups | — | `meetups.photos` set | photo montage + headline |
| companies | — | `companies.logos` set | count + logo chips |
| outro | See you next year | always | `outro` |

## Copy rules

- Titles ≤ 6 words, body ≤ 12 words. A line must stay on screen ≥ 0.5 s + 0.3 s per word.
- Rounded numbers must stay true: 48% is "nearly half", not "half".
- Interpretation only when the data shows it. "Building agents → measuring them" is fine only if the shift really is agents → evals.
- Playful beats neutral: "Data talk is lunch talk", "Weekend? What weekend?", "We see you".
- Write captions in the community's language if asked. Hebrew/Arabic text needs `direction: rtl` on the text blocks.

## Fill the config

Copy `assets/wrapped_config_example.json` to the work folder and fill it in. Delete blocks you have no data for: the scene is skipped. Show the user the scene list with captions as a short table and get a yes before building, unless they said to just go.
