# Phase 4: Enrich with the user's assets

Ask for all of these in one short list after the first draft. Each one is optional.

## Logo

- **Animated loop** (best): `logo.video`. Convert webm/gif to H.264 first:
  `ffmpeg -i loop.webm -c:v libx264 -crf 16 -pix_fmt yuv420p -an loop.mp4`. The script masks it with a radial fade. Sample the loop's background colour and set it as `palette.navy`, so the edges disappear.
- **Static image**: `logo.image` (square-ish PNG/SVG).

## Community stats (from the website or the user)

`outro.members`, `companies.count`, `events.headline` ("7 webinars"), `meetups.headline`/`line` ("2 meetups" / "150+ people in the room"). These are community facts, not chat counts, so whole numbers are fine.

## Photos (`meetups.photos`)

- 4–10 photos, portrait 9:16 ideal (landscape is centre-cropped). Order: wide room shot first, talks, crowd, closing shot.
- The script adds a gentle zoom per photo and a dark gradient under the text, so no extra treatment is needed.
- Photos show real people: use event photos the community already published, and skip close-ups of anyone who opted out.

## Speakers (`events.speakers`)

Up to 8 `{name, photo}`. First names only are shown; a speaker without a photo gets initials.

## Company logos (`companies.logos`)

Up to 10. Wordmark files: `{file}`. Icon-only files: `{file, label}`. Trim whitespace first, or wordmarks render tiny:
```python
from PIL import Image, ImageChops
im = Image.open(f).convert("RGBA"); bg = Image.new("RGBA", im.size, (255,255,255,255))
d = ImageChops.difference(Image.alpha_composite(bg, im).convert("RGB"), Image.new("RGB", im.size, "white"))
im.crop(d.convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()).save(f)
```
Free icon fallback: `npm pack simple-icons` (SVG marks; fill with the brand hex from its data file). Only use logos of companies the members actually come from.

## Music

- **Only a file the user uploads.** Never fetch songs from YouTube/Spotify.
- Commercial songs burned into the file can get the video muted or blocked on Instagram/TikTok/YouTube. Offer two versions: **silent**, for adding the song from the platform's licensed music library, and **with music**, for WhatsApp/LinkedIn, the user's call.
- Mix in without re-rendering:
```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 wrapped.mp4)
ffmpeg -i wrapped.mp4 -ss START -i song.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -af "afade=t=in:d=0.5,afade=t=out:st=$(echo "$D-2.5"|bc):d=2.5,loudnorm=I=-14:TP=-1.5" -shortest wrapped-music.mp4
```
  Pick `START` at the song's first strong bar (listen, or look for the first loud peak with `ffmpeg -af astats`).
