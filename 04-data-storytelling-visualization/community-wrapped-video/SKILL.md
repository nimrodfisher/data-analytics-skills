---
name: community-wrapped-video
description: Build a Spotify-Wrapped-style recap video for a community or team from a WhatsApp chat export. Use for any wrapped, year-in-review or recap video of a group.
---

# Community Wrapped Video

Turns a group chat export into a 60–75 s vertical (9:16) recap video, one bold stat per scene, rendered with the open-source HyperFrames (HTML + GSAP → MP4). Everything on screen is a **percentage or a community-level fact**. No message counts, names, phone numbers or quoted messages.

## When to use
- A community, team or group wants a "Wrapped", year-in-review or recap video
- The group talks on WhatsApp, and the organiser can export the chat
- Turning chat activity plus event photos, speakers and logos into a shareable social clip

## Process

Work in phases with **gradual exposure**: read only the reference file for the phase you are in, and ask the user only for what that phase needs. A first draft from just the chat export is the fastest way to get useful feedback. Read `references/privacy.md` once, before showing the user any data output, and follow it throughout.

| Phase | Read | Ask the user for | Output |
|---|---|---|---|
| 0. Intake | `references/phase_0_intake.md` | Chat export + time zones + name/period | Inputs confirmed |
| 1. Data | `references/phase_1_data.md` | Topic keywords (optional) | `stats.json` |
| 2. Story | `references/phase_2_story.md` | Approve captions | `wrapped.config.json` |
| 3. Build | `references/phase_3_build.md` | Nothing | Draft MP4 |
| 4. Enrich | `references/phase_4_enrich.md` | Logo, photos, company logos, music | Final MP4 |

1. **Intake**: ask for the export and three quick facts in one message, then start.
2. **Stats**: run `scripts/wrapped_stats.py` (pandas + stdlib only). With no arguments it runs a synthetic demo.
3. **Read the chat** for the busiest day and the recurring debate. Write those captions from what is actually there.
4. **Config**: copy `assets/wrapped_config_example.json`, fill it in, delete blocks without data (their scenes are skipped), and get the user's OK on the captions.
5. **Build**: `npx hyperframes init`, vendor GSAP, run `scripts/build_video.py`, then `check` → `snapshot` → look → render once.
6. **Enrich**: after the first draft, ask for logo, photos, speakers, company logos and music in one short list, then rebuild.
7. **Deliver**: send the MP4 (silent, plus a music version if a song was supplied) and a zip of the project with `stats.json` and the config. Never include the raw export.

### Non-negotiables
1. **Percentages, not counts**: small raw numbers make a community look quiet. `_internal` counts are for sanity checks only.
2. **No people from the chat on screen**: no names, numbers, quotes, screenshots or per-person rankings.
3. **Honest copy**: every caption must be true of the data; never invent interpretations.
4. **User-supplied media only**: logos, photos and music come from the user or their own site. Never download commercial music; explain platform licensing.
5. **One render per request**: check and snapshot first.

## Inputs the skill needs
- **Required**: WhatsApp group export (`.zip` or `.txt`, without media), time zone of the exporting phone, the community's time zone, community name and period label
- **Optional, phase 4**: logo (animated loop or image), brand colour, community stats (members, companies, events), event photos, speaker headshots, company logos, a music file, which days count as the weekend
- **Environment**: Python 3 + pandas, Node 18+ (`npx hyperframes`), ffmpeg, headless Chrome (installed by HyperFrames)

## Output
- `stats.json`: privacy-safe percentages (no personal data)
- `wrapped.config.json`: captions and asset paths
- A HyperFrames project: `index.html` + one file per scene, editable by hand
- `wrapped.mp4` (silent) and, optionally, `wrapped-music.mp4`
