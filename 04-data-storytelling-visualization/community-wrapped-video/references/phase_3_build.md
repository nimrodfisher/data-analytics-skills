# Phase 3: Build

## Setup (once)

```bash
npx -y hyperframes@latest init my-wrapped --non-interactive --resolution=portrait --example=blank
```

This also installs the HyperFrames agent skills (`hyperframes`, `hyperframes-cli`). If they are listed, read `hyperframes` before editing scenes by hand.

**Vendor GSAP** (sandboxes often block CDNs, and renders must not fetch anything):
```bash
cd /tmp && npm pack gsap@3 -q && tar xzf gsap-*.tgz && cp package/dist/gsap.min.js PATH/my-wrapped/assets/
```

**Emoji font**: headless Chrome may have none. Point `emoji_font` in the config at a colour emoji `.ttf` (Linux: `/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf`), or drop the emoji scene.

## Generate, check, look, render

```bash
python3 -I scripts/build_video.py --stats stats.json --config wrapped.config.json --project my-wrapped
cd my-wrapped
npx hyperframes check                                   # lint + layout + motion + contrast
npx hyperframes snapshot --at 1.5,11,16,25,40,60       # look at the busiest moments
npx hyperframes render --output ../wrapped.mp4         # ~3 min for 70 s
```

Pick snapshot times from the printed scene list (`id@duration`, cumulative). Read the contact sheet before rendering.

## Design system the script uses

- 1080×1920, 30 fps. Text column x 120–780, y 288–1248: the social-app safe zone. Decorative shapes may bleed.
- Fonts: Archivo Black (display), Inter (body), Space Mono (labels), all bundled with HyperFrames. Type never below 28 px.
- Each scene floods in its colour as a circle growing from a point over the previous scene's colour. Content rises in with a short blur, then blurs out 0.4 s before the cut. Slow-rotating circles keep the background alive.
- Palette: lime, violet, pink, orange, cyan, deep purple, red, yellow, paper, navy. Override any key with `palette` in the config (e.g. the brand colour as `navy` and `lime`).

## Common check warnings → fix

| Warning | Fix |
|---|---|
| `line_unread` | shorten the caption or bring it in earlier |
| text overflow / safe-zone | shorter caption; the script auto-fits headline sizes only |
| labels visible before the flood | every element in a scene must be animated in (the script does this; keep it when hand-editing) |
| `dead_stretch` in photo montage | fine, photos change; ignore |
| `film_silent` | expected until phase 4 adds music |

Hand edits go in `compositions/<scene>.html`. Re-running `build_video.py` overwrites them, so either edit the script or stop re-generating.
