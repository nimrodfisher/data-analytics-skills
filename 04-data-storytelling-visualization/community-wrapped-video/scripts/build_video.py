"""Write a HyperFrames project (index.html + one file per scene) from stats.json and wrapped.config.json.

Usage:
  python3 -I build_video.py --stats stats.json --config wrapped.config.json --project ./my-wrapped

The project folder must already exist (`npx hyperframes init ...`) and hold assets/gsap.min.js.
Asset paths in the config are relative to the config file; they are copied into <project>/assets/.
Scenes without data or config are skipped. Every on-screen figure is a percentage or a
community-level fact from the config — never a message count, a name or a phone number.
"""
import argparse, datetime, json, pathlib, shutil, sys

ap = argparse.ArgumentParser()
ap.add_argument("--stats", required=True)
ap.add_argument("--config", required=True)
ap.add_argument("--project", required=True)
a = ap.parse_args()

S = json.load(open(a.stats))
CFG_PATH = pathlib.Path(a.config).resolve()
CFG = json.load(open(CFG_PATH))
OUT = pathlib.Path(a.project).resolve()
COMP, ASSETS = OUT / "compositions", OUT / "assets"
COMP.mkdir(exist_ok=True); ASSETS.mkdir(exist_ok=True)
for old in COMP.glob("*.html"):
    old.unlink()
if not (ASSETS / "gsap.min.js").exists():
    sys.exit("assets/gsap.min.js is missing — see references/build.md (vendor GSAP).")

INK, PAPER = "#0B0B14", "#F4F1EA"
C = dict(lime="#C6F432", violet="#5B3DF5", pink="#FF4FA3", orange="#FF7A1A", cyan="#3DDCFF",
         deep="#24135E", red="#FF3B3B", yellow="#FFD23F", blue="#3B82F6", navy="#172533")
C.update(CFG.get("palette", {}))
SRC = CFG.get("source_line", "Source: WhatsApp group export")
MEDIA_EXT = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif", ".mp4", ".webm", ".mov", ".ttf", ".otf", ".woff", ".woff2"}
CAP = CFG.get("captions", {})


def asset(rel, sub=""):
    """Copy a config-relative asset into the project and return its project path."""
    src = (CFG_PATH.parent / rel).resolve()
    if not src.exists():
        sys.exit(f"Asset not found: {src}")
    if src.suffix.lower() not in MEDIA_EXT:  # only media gets copied into the shareable project
        sys.exit(f"Refusing to copy {src.name}: allowed types are {', '.join(sorted(MEDIA_EXT))}")
    dst_dir = ASSETS / sub; dst_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst_dir / src.name)
    return f"assets/{sub + '/' if sub else ''}{src.name}"


def fit(text, width=660, max_px=250, em=0.78):
    """Largest display size that keeps `text` on one line inside `width`."""
    return int(min(max_px, width / (em * max(len(text), 1))))


BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:%(prev)s;color:%(fg)s}
#%(id)s-flood{position:absolute;inset:0;background:%(bg)s}
.%(id)s-deco{position:absolute;border-radius:50%%;pointer-events:none}
#%(id)s-col{position:absolute;left:120px;top:288px;width:660px;height:960px;display:flex;flex-direction:column;justify-content:center;gap:28px}
#%(id)s-col .mono{font-family:'Space Mono',monospace;font-size:30px;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
#%(id)s-col .h{font-family:'Archivo Black',sans-serif;font-size:76px;line-height:1.02;letter-spacing:-.02em}
#%(id)s-col .p{font-family:Inter,sans-serif;font-weight:700;font-size:44px;line-height:1.2}
#%(id)s-col .src{font-family:'Space Mono',monospace;font-size:28px;opacity:.75;margin-top:8px}
#%(id)s-col .num{font-variant-numeric:tabular-nums}
"""
scenes = []          # (id, duration)
prev_bg = [C["navy"]]  # background of the scene before, so each new scene floods over it


def scene(sid, dur, bg, fg, body, css="", js="", deco="", flood=True, origin="50% 50%", exit_=True):
    prev = prev_bg[0]
    css_all = BASE_CSS % dict(id=sid, bg=bg, fg=fg, prev=prev if flood else bg) + css
    flood_js = (f"tl.fromTo('#{sid}-flood',{{clipPath:'circle(0% at {origin})'}},"
                f"{{clipPath:'circle(150% at {origin})',duration:0.5,ease:'power2.inOut'}},0);") if flood else ""
    exit_js = (f"tl.to('#{sid}-col > *',{{opacity:0,filter:'blur(8px)',duration:0.2,ease:'power3.in',stagger:0.03}},{dur-0.38:.2f});") if exit_ else ""
    deco_js = (f"tl.fromTo('.{sid}-deco',{{rotation:0}},{{rotation:16,duration:{dur},ease:'none'}},0);") if f"{sid}-deco" in deco else ""
    (COMP / f"{sid}.html").write_text(f"""<template>
  <style>{css_all}</style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div id="{sid}-flood" data-layout-ignore></div>
    {deco}
    <div id="{sid}-col">
{body}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {flood_js}
    {deco_js}
{js}
    {exit_js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
""")
    scenes.append((sid, dur)); prev_bg[0] = bg


def rise(sel, t, d=0.6, y=40, stagger=0):
    return (f"    tl.fromTo('{sel}',{{opacity:0,y:{y},filter:'blur(8px)'}},"
            f"{{opacity:1,y:0,filter:'blur(0px)',duration:{d},ease:'expo.out',stagger:{stagger}}},{t});\n")


def slam(sel, t):
    return (f"    tl.fromTo('{sel}',{{opacity:0,scale:1.5,filter:'blur(14px)'}},{{opacity:1,scale:1,filter:'blur(0px)',"
            f"duration:0.5,ease:'expo.out',transformOrigin:'0% 50%'}},{t});\n")


def count(sel, to, t, d=1.3):
    return (f"    (()=>{{const o={{v:0}};tl.fromTo(o,{{v:0}},{{v:{to},duration:{d},ease:'power3.out',"
            f"onUpdate:()=>{{document.querySelector('{sel}').textContent=Math.round(o.v);}}}},{t});}})();\n")


def bars_in(sel, t, stagger=0.06):
    return f"    tl.fromTo('{sel}',{{scaleY:0}},{{scaleY:1,duration:0.7,ease:'expo.out',stagger:{stagger}}},{t});\n"


def ring(sid, size, x, y, color, border=0):
    st = f"border:{border}px solid {color};" if border else f"background:{color};"
    return (f'<div class="{sid}-deco" data-layout-ignore style="width:{size}px;height:{size}px;'
            f'left:{x}px;top:{y}px;{st}"></div>')


def loop_video(sid, src, size, top, dur):
    return (f'<div data-layout-ignore style="position:absolute;left:{(1080-size)//2}px;top:{top}px;width:{size}px;height:{size}px;'
            f'-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 71%);mask-image:radial-gradient(circle,#000 52%,transparent 71%)">'
            f'<video id="{sid}-loop" class="clip" data-start="0" data-duration="{dur}" muted playsinline src="{src}" '
            f'style="position:absolute;left:0;top:0;width:{size}px;height:{size}px;object-fit:cover"></video></div>')


def logo_block(sid, dur, size, top):
    lg = CFG.get("logo", {})
    if lg.get("video"):
        return loop_video(sid, asset(lg["video"]), size, top, dur)
    if lg.get("image"):
        return (f'<img data-layout-ignore src="{asset(lg["image"])}" style="position:absolute;left:{(1080-size)//2}px;'
                f'top:{top}px;width:{size}px;height:{size}px;object-fit:contain">')
    return ""


name = CFG.get("community", "Our community")
period = CFG.get("period_label", "")

# 1 — hook
logo = logo_block("intro", 3.6, 700, 170)
scene("intro", 3.6, C["navy"], "#fff", f"""
      <div id="intro-name" class="h" style="font-size:{fit(name, max_px=150)}px;line-height:.95">{name}</div>
      <div id="intro-wrapped" class="h" style="font-size:112px;color:{C['lime']}">{CFG.get('title_word', 'WRAPPED')}</div>
      {f'<div id="intro-range" class="p" style="background:{C["lime"]};color:{INK};padding:14px 26px;border-radius:60px;align-self:flex-start;font-size:38px">{period}</div>' if period else ''}""",
      css="#intro-col{justify-content:flex-end !important}" if logo else "",
      js=slam("#intro-wrapped", 0.3) + (rise("#intro-range", 0.75) if period else ""),
      deco=logo or ring("intro", 900, 560, -260, C["violet"]) + ring("intro", 620, -300, 1380, C["pink"]), flood=False)

# 2 — questions
scene("questions", 5.0, C["violet"], "#fff", f"""
      <div id="q-k" class="mono">Curious minds</div>
      <div id="q-n" class="h num" style="font-size:270px;line-height:.9;color:{C['lime']}"><span id="q-c">0</span>%</div>
      <div id="q-l" class="h" style="font-size:76px">of all messages were questions</div>
      <div id="q-s" class="src">{SRC}</div>""",
      js=rise("#q-k", 0.35, y=20) + rise("#q-n", 0.45) + count("#q-c", S["questions_pct"], 0.45) + rise("#q-l", 0.7) + rise("#q-s", 1.6, y=0),
      deco=ring("questions", 1100, 420, 1300, C["deep"]) + ring("questions", 300, -120, 90, C["pink"]), origin="50% 30%")

# 3 — months
months = {m: v for m, v in S["months_pct"].items() if v > 0}
if len(months) >= 2:
    lab = {m: datetime.date.fromisoformat(m + "-01").strftime("%b") for m in months}
    top_m = max(months, key=months.get)
    n = len(months); gap = 24 if n > 6 else 46; bw = int((660 - gap * (n - 1)) / n); mx = max(months.values())
    bars = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:{bw}px;height:470px">'
        f'<div class="h num months-v" style="font-size:{min(44, int(bw/2.4))}px;margin-bottom:10px">{v}%</div>'
        f'<div class="months-bar" style="width:{bw}px;height:{round(v/mx*360)}px;background:{INK if m==top_m else "rgba(11,11,20,.28)"};border-radius:14px 14px 0 0;transform-origin:50% 100%"></div>'
        f'<div class="mono months-l" style="font-size:28px;margin-top:12px">{lab[m]}</div></div>' for m, v in months.items())
    share = months[top_m]
    mname = f"{datetime.date.fromisoformat(top_m + '-01'):%B}"
    standout = share >= 1.5 * (100 / n)  # only call a month "on fire" if it clearly beats an even split
    title = CAP.get("months") or (f"Nearly half the talk: {mname}" if 40 <= share < 50 else
                                  f"{mname} was on fire" if standout else "Busy all year round")
    note = "Share of messages" + (f" · {lab[next(iter(months))]} from the {int(S['period']['first'][-2:])}th" if S["period"]["first_month_partial"] else "")
    scene("months", 4.6, C["pink"], INK, f"""
      <div id="months-k" class="mono">Busiest month</div>
      <div id="months-t" class="h">{title}</div>
      <div id="months-chart" style="display:flex;gap:{gap}px;align-items:flex-end">{bars}</div>
      <div id="months-s" class="src">{note}</div>""",
          js=rise("#months-k", 0.35, y=20) + rise("#months-t", 0.45) + bars_in(".months-bar", 0.9, 0.08) +
             rise(".months-l", 0.9, d=0.4, y=0) + rise(".months-v", 1.2, d=0.4, y=10, stagger=0.08) + rise("#months-s", 1.3, y=0),
          deco=ring("months", 520, 700, 40, C["orange"]), origin="80% 20%")

# 4 — clock
ph = S["peak_hour"]
clock_cap = CAP.get("peak_hour") or ("Morning people" if ph < 11 else "Lunch-break talk" if ph < 14 else
                                     "Afternoon rush" if ph < 18 else "Evening sessions" if ph < 22 else "Night owls")
hb = "".join(f'<div class="clock-bar" style="width:20px;height:{max(4, round(v*230))}px;background:{INK if i==ph else "rgba(11,11,20,.3)"};border-radius:6px 6px 0 0;transform-origin:50% 100%"></div>'
             for i, v in enumerate(S["hours_rel"]))
scene("clock", 4.6, C["orange"], INK, f"""
      <div id="clock-k" class="mono">Peak hour</div>
      <div id="clock-n" class="h num" style="font-size:200px;line-height:.9">{ph}:00</div>
      <div id="clock-t" class="h" style="font-size:68px">{clock_cap}</div>
      <div id="clock-chart" style="display:flex;gap:7px;align-items:flex-end;height:240px">{hb}</div>
      <div id="clock-x" class="mono" style="display:flex;justify-content:space-between;font-size:28px;width:652px"><span>00</span><span>06</span><span>12</span><span>18</span><span>23</span></div>
      <div id="clock-s" class="src">Messages by hour, local time</div>""",
      js=rise("#clock-k", 0.35, y=20) + slam("#clock-n", 0.45) + rise("#clock-t", 1.0) + bars_in(".clock-bar", 1.4, 0.025) + rise("#clock-x", 1.5, y=0) + rise("#clock-s", 1.5, y=0),
      deco=ring("clock", 700, 600, -200, C["yellow"]) + ring("clock", 400, -200, 1500, INK, 36), origin="20% 80%")

# 5 — weekdays
wd = S["weekdays_pct"]; wx = max(wd.values()) or 1
weekend = CFG.get("weekend_days", ["Saturday", "Sunday"])
ranked = sorted(wd, key=wd.get, reverse=True)
hot_weekend = next((d for d in ranked[:2] if d in weekend), None)
star = hot_weekend or ranked[0]
wb = "".join(
    f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:380px;width:70px">'
    f'<div class="mono num" style="font-size:28px;margin-bottom:8px;opacity:{1 if d==star else .55}">{v}%</div>'
    f'<div class="days-bar" style="width:70px;height:{round(v/wx*290)}px;background:{C["lime"] if d==star else "rgba(255,255,255,.22)"};border-radius:12px 12px 0 0;transform-origin:50% 100%"></div>'
    f'<div class="mono" style="font-size:28px;margin-top:12px">{d[0]}</div></div>' for d, v in wd.items())
t1, t2 = (f"{star}s were busy.", "Weekend? What weekend?") if hot_weekend else (f"{star}s ruled.", "The group’s favourite day")
scene("days", 4.6, INK, "#fff", f"""
      <div id="days-k" class="mono" style="color:{C['lime']}">{star} · {wd[star]}% of messages</div>
      <div id="days-t" class="h">{CAP.get('weekday_title', t1)}</div>
      <div id="days-t2" class="h" style="color:{C['lime']};font-size:64px">{CAP.get('weekday_line', t2)}</div>
      <div id="days-chart" style="display:flex;gap:28px;align-items:flex-end">{wb}</div>
      <div id="days-s" class="src">Share of messages by weekday</div>""",
      js=rise("#days-k", 0.35, y=20) + rise("#days-t", 0.45) + bars_in(".days-bar", 0.8) + rise("#days-chart .mono", 0.8, d=0.4, y=0) + rise("#days-t2", 1.9) + rise("#days-s", 1.5, y=0),
      deco=ring("days", 860, 520, 1250, C["violet"]), origin="50% 100%")

# 6 — top topics
top = list(S["topics_pct"].items())[:5]
if top:
    rows = "".join(
        f'<div class="topics-row" style="display:flex;align-items:center;gap:28px">'
        f'<div class="h num" style="font-size:{110 if i==0 else 64}px;width:{110 if i==0 else 70}px;color:{C["violet"]}">{i+1}</div>'
        f'<div><div class="h" style="font-size:{min(92 if i==0 else 54, fit(k, 500, 92, .62))}px">{k}</div>'
        f'<div class="mono" style="font-size:28px;opacity:.75">{v}% of topic talk</div></div></div>' for i, (k, v) in enumerate(top))
    scene("topics", 5.6, C["cyan"], INK, f"""
      <div id="topics-k" class="mono">Your top topics</div>
      <div id="topics-list" style="display:flex;flex-direction:column;gap:26px">{rows}</div>
      <div id="topics-s" class="src">Share of topic mentions</div>""",
          js=rise("#topics-k", 0.35, y=20) + rise(".topics-row", 0.55, y=60, stagger=0.28) + rise("#topics-s", 1.7, y=0),
          deco=ring("topics", 760, 560, -180, C["lime"]) + ring("topics", 300, -100, 1560, C["violet"]), origin="50% 0%")

# 7 — plot twist: a new topic led the latest full month
sh = S.get("topic_shift")
if sh:
    mname = datetime.date.fromisoformat(sh["month"] + "-01").strftime("%B")
    scene("shift", 4.6, C["deep"], "#fff", f"""
      <div id="shift-k" class="mono" style="color:{C['cyan']}">{mname} plot twist</div>
      <div id="shift-t" class="h" style="font-size:68px">The crown moved to</div>
      <div id="shift-n" class="h" style="font-size:{fit(sh['topic'], max_px=210)}px;line-height:.9;color:{C['lime']}">{sh['topic']}</div>
      <div id="shift-p" class="p">{sh['topic_pct']}% of {mname}’s topic talk. {sh['previous_leader']}: {sh['previous_leader_pct']}%</div>
      {f'<div id="shift-q" class="h" style="font-size:58px;color:{C["cyan"]}">{CAP["shift_line"]}</div>' if CAP.get("shift_line") else ''}""",
          js=rise("#shift-k", 0.35, y=20) + rise("#shift-t", 0.45) + slam("#shift-n", 1.0) + rise("#shift-p", 1.4) + (rise("#shift-q", 2.3) if CAP.get("shift_line") else ""),
          deco=ring("shift", 900, -420, -300, C["violet"]) + ring("shift", 420, 700, 1500, C["lime"], 30), origin="100% 50%")

# 8 — debate of the year (needs a human-picked topic)
db = CAP.get("debate")
if db:
    scene("debate", 4.6, C["red"], "#fff", f"""
      <div id="debate-k" class="mono">Debate of the year</div>
      <div id="debate-t" class="h" style="font-size:{fit(db['subject'], max_px=120)}px">{db['subject']}</div>
      <div id="debate-t2" class="h" style="font-size:80px">{db['question']}</div>
      <div id="debate-pills" style="display:flex;gap:24px">
        <div id="debate-a" class="h" style="font-size:64px;background:#fff;color:{C['red']};padding:16px 40px;border-radius:80px">{db.get('side_a', 'KEEP')}</div>
        <div id="debate-b" class="h" style="font-size:64px;background:{INK};color:#fff;padding:16px 40px;border-radius:80px">{db.get('side_b', 'KILL')}</div>
      </div>
      {f'<div id="debate-p" class="p">{db["note"]}</div>' if db.get('note') else ''}""",
          js=rise("#debate-k", 0.35, y=20) + rise("#debate-t", 0.45) + rise("#debate-t2", 0.75) +
             "    tl.fromTo('#debate-a',{opacity:0,x:-260,filter:'blur(10px)'},{opacity:1,x:0,filter:'blur(0px)',duration:0.45,ease:'expo.out'},1.3);\n"
             "    tl.fromTo('#debate-b',{opacity:0,x:260,filter:'blur(10px)'},{opacity:1,x:0,filter:'blur(0px)',duration:0.45,ease:'expo.out'},1.45);\n" +
             (rise("#debate-p", 2.0) if db.get("note") else ""),
          deco=ring("debate", 640, 640, 1200, INK) + ring("debate", 360, -150, 60, "#fff", 30), origin="0% 50%")

# 9 — busiest day
bd = S["busiest_day"]
bd_date = datetime.date.fromisoformat(bd["date"]).strftime("%b %-d")
scene("peak", 4.8, C["yellow"], INK, f"""
      <div id="peak-k" class="mono">Busiest day</div>
      <div id="peak-n" class="h" style="font-size:180px;line-height:.9">{bd_date}</div>
      <div id="peak-p" class="h" style="font-size:64px"><span id="peak-c" class="num">0</span>% of the season’s talk in one day</div>
      {f'<div id="peak-q" class="p">{CAP["busiest_day"]}</div>' if CAP.get("busiest_day") else ''}""",
      js=rise("#peak-k", 0.35, y=20) + rise("#peak-n", 0.45) + rise("#peak-p", 0.8) + count("#peak-c", bd["pct"], 0.8, d=1.2) + (rise("#peak-q", 1.4) if CAP.get("busiest_day") else ""),
      deco=ring("peak", 760, 520, -240, C["orange"]) + ring("peak", 500, -260, 1420, INK), origin="50% 50%")

# 10 — the quiet ones
scene("voices", 4.4, PAPER, INK, f"""
      <div id="voices-k" class="mono">The voices</div>
      <div id="voices-n" class="h num" style="font-size:270px;line-height:.9;color:{C['violet']}"><span id="voices-c">0</span>%</div>
      <div id="voices-t2" class="h" style="font-size:72px">of voices spoke up exactly once.</div>
      <div id="voices-p" class="p" style="color:{C['violet']}">{CAP.get('voices_line', 'We see you. Say more next year.')}</div>""",
      js=rise("#voices-k", 0.35, y=20) + rise("#voices-n", 0.45) + count("#voices-c", S["voices"]["one_message_pct"], 0.45) + rise("#voices-t2", 0.8) + rise("#voices-p", 1.4),
      deco=ring("voices", 700, 620, -300, C["lime"]) + ring("voices", 420, -180, 1480, C["pink"]), origin="50% 0%")

# 11 — emoji
if S.get("top_emoji"):
    emoji_font = CFG.get("emoji_font") or next((f for f in ["/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"] if pathlib.Path(f).exists()), None)
    css = f"@font-face{{font-family:'Noto Color Emoji';src:url('{asset(emoji_font, 'fonts')}')}}" if emoji_font else ""
    scene("emoji", 3.8, C["lime"], INK, f"""
      <div id="emoji-k" class="mono">Emoji of the year</div>
      <div id="emoji-e" style="font-family:'Noto Color Emoji';font-size:300px;line-height:1">{S['top_emoji']}</div>
      <div id="emoji-t" class="h" style="font-size:72px">Our most-used emoji.</div>
      {f'<div id="emoji-p" class="p">{CAP["emoji_line"]}</div>' if CAP.get("emoji_line") else ''}""",
          css=css,
          js=rise("#emoji-k", 0.35, y=20) + "    tl.fromTo('#emoji-e',{opacity:0,scale:.3,rotation:-20},{opacity:1,scale:1,rotation:0,duration:0.6,ease:'back.out(1.6)',transformOrigin:'30% 60%'},0.45);\n" +
             rise("#emoji-t", 1.1) + (rise("#emoji-p", 1.5) if CAP.get("emoji_line") else ""),
          deco=ring("emoji", 820, 500, 1200, C["violet"]) + ring("emoji", 340, 760, 120, INK, 34), origin="50% 50%")

# 12 — events / speakers
ev = CFG.get("events")
if ev:
    sp = ev.get("speakers", [])[:8]
    av = "".join(
        f'<div class="ev-av" style="display:flex;flex-direction:column;align-items:center;gap:10px;width:140px">'
        + (f'<img src="{asset(s["photo"], "speakers")}" style="width:140px;height:140px;border-radius:50%;object-fit:cover;border:6px solid #fff">' if s.get("photo") else
           f'<div class="h" style="width:140px;height:140px;border-radius:50%;border:6px solid #fff;background:{INK};display:flex;align-items:center;justify-content:center;font-size:48px">{"".join(w[0] for w in s["name"].split()[:2]).upper()}</div>')
        + f'<div class="mono" style="font-size:28px">{s["name"].split()[0]}</div></div>' for s in sp)
    scene("events", 5.4, C["blue"], "#fff", f"""
      <div id="ev-k" class="mono">Beyond the chat</div>
      <div id="ev-n" class="h" style="font-size:{fit(ev['headline'], max_px=120)}px;line-height:.9">{ev['headline']}</div>
      {f'<div id="ev-grid" style="display:flex;flex-wrap:wrap;gap:26px 33px;margin-top:12px">{av}</div>' if sp else ''}
      {f'<div id="ev-s" class="src">{ev["note"]}</div>' if ev.get('note') else ''}""",
          js=rise("#ev-k", 0.35, y=20) + rise("#ev-n", 0.45) +
             ("    tl.fromTo('.ev-av',{opacity:0,scale:.4},{opacity:1,scale:1,duration:0.5,ease:'back.out(1.7)',stagger:0.1},1.0);\n" if sp else "") +
             (rise("#ev-s", 1.8, y=0) if ev.get("note") else ""),
          deco=ring("events", 700, 620, -320, "#fff", 34), origin="50% 100%")

# 13 — photo montage
mt = CFG.get("meetups")
if mt and mt.get("photos"):
    ph_list = [asset(p, "photos") for p in mt["photos"][:10]]
    dur = 6.6; pd_ = round((dur - 0.3) / len(ph_list), 2)
    photos = "".join(f'<div id="mt-ph{i}" class="clip" data-start="{0.3+i*pd_:.2f}" data-duration="{pd_ if i<len(ph_list)-1 else dur-0.3-i*pd_:.2f}" '
                     f'style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden" data-layout-ignore>'
                     f'<img class="mt-img" src="{p}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></div>'
                     for i, p in enumerate(ph_list))
    scrim = ('<div data-layout-ignore style="position:absolute;left:0;right:0;top:420px;bottom:0;background:linear-gradient(to bottom,'
             'rgba(11,11,20,0) 0%,rgba(11,11,20,.82) 38%,rgba(11,11,20,.94) 60%,rgba(11,11,20,.96) 100%)"></div>')
    scene("meetups", dur, INK, "#fff", f"""
      <div id="mt-k" class="mono" style="color:{C['lime']}">In real life</div>
      <div id="mt-n" class="h" style="font-size:{fit(mt['headline'], max_px=120)}px;line-height:.9">{mt['headline']}</div>
      {f'<div id="mt-p" class="h" style="font-size:64px">{mt["line"]}</div>' if mt.get('line') else ''}
      {f'<div id="mt-s" class="mono">{mt["hosts"]}</div>' if mt.get('hosts') else ''}""",
          css="#meetups-col{justify-content:flex-end !important}",
          js="".join(f"    tl.fromTo('#mt-ph{i} .mt-img',{{scale:1.12}},{{scale:1,duration:{pd_+0.1:.2f},ease:'power2.out'}},{0.3+i*pd_:.2f});\n" for i in range(len(ph_list)))
             + rise("#mt-k", 0.5, y=20) + rise("#mt-n", 0.6) + (rise("#mt-p", 1.1) if mt.get("line") else "") + (rise("#mt-s", 1.5, y=0) if mt.get("hosts") else ""),
          deco=photos + scrim)

# 14 — where members work
co = CFG.get("companies")
if co and co.get("logos"):
    chips = "".join(
        f'<div class="co-chip" style="width:315px;height:96px;background:#fff;border-radius:22px;border:3px solid {INK};display:flex;align-items:center;justify-content:center;gap:14px;padding:14px 22px">'
        + (f'<img src="{asset(l["file"], "logos")}" style="max-width:260px;max-height:58px;object-fit:contain">' if not l.get("label") else
           f'<img src="{asset(l["file"], "logos")}" style="width:48px;height:48px;object-fit:contain"><span class="p" style="font-size:36px;color:{INK}">{l["label"]}</span>')
        + "</div>" for l in co["logos"][:10])
    has_n = co.get("count") is not None
    scene("companies", 5.4, PAPER, INK, f"""
      <div id="co-k" class="mono">Where we work</div>
      {f'<div id="co-n" class="h" style="font-size:150px;line-height:.9"><span id="co-c" class="num">0</span></div>' if has_n else ''}
      <div id="co-p" class="h" style="font-size:60px">{'companies, including' if has_n else 'Our members come from'}</div>
      <div id="co-grid" style="display:flex;flex-wrap:wrap;gap:18px 30px">{chips}</div>""",
          js=rise("#co-k", 0.35, y=20) + (rise("#co-n", 0.45) + count("#co-c", co["count"], 0.45) if has_n else "") + rise("#co-p", 0.8) +
             "    tl.fromTo('.co-chip',{opacity:0,scale:.6,y:30},{opacity:1,scale:1,y:0,duration:0.45,ease:'back.out(1.6)',stagger:0.07},1.2);\n",
          deco=ring("companies", 520, 700, -200, C["lime"]), origin="50% 0%")

# 15 — outro
oc = CFG.get("outro", {})
logo = logo_block("outro", 5.4, 640, 220)
scene("outro", 5.4, C["navy"], "#fff", f"""
      {f'<div id="outro-m" class="h" style="font-size:72px"><span style="color:{C["lime"]}">{oc["members"]}</span> members</div>' if oc.get('members') else ''}
      <div id="outro-t" class="h" style="font-size:100px;color:{C['lime']}">{oc.get('signoff', 'See you next year.')}</div>
      {f'<div id="outro-u" class="mono" style="font-size:32px">{oc["url"]}</div>' if oc.get('url') else ''}""",
      css="#outro-col{justify-content:flex-end !important}" if logo else "",
      js=(rise("#outro-m", 0.5) if oc.get("members") else "") + rise("#outro-t", 1.2) + (rise("#outro-u", 1.8, y=0) if oc.get("url") else ""),
      deco=logo, exit_=False)

# root timeline
t, hosts = 0.0, []
for sid, dur in scenes:
    hosts.append(f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                 f'data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')
    t += dur
(OUT / "index.html").write_text(f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {INK}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{t:.2f}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print(f"{len(scenes)} scenes, {t:.1f}s:", ", ".join(f"{s}@{d}" for s, d in scenes))
