"""Turn a WhatsApp group-chat export into privacy-safe "Wrapped" stats (stats.json).

Usage:
  python3 -I wrapped_stats.py                       # demo on a synthetic chat, no data needed
  python3 -I wrapped_stats.py EXPORT.zip|EXPORT.txt --export-tz Europe/London --community-tz America/New_York \
      [--topics topics.json] [--date-order auto|dmy|mdy] [--out stats.json]

Everything meant for the screen is a percentage. Raw counts go under "_internal" for sanity checks
and must never be shown. No names or phone numbers are written to the output.
Dependencies: pandas + standard library. A .zip export is read in memory and never extracted.
"""
import argparse, collections, io, json, random, re, sys, zipfile
import pandas as pd

DEFAULT_TOPICS = {  # regex per topic, case-insensitive; replace with --topics for your community
    "Claude": r"claude", "ChatGPT": r"chatgpt|openai|\bgpt", "Gemini": r"gemini", "Cursor": r"cursor",
    "Agents": r"agent", "Evals": r"\beval", "MCP": r"\bmcp\b", "Skills": r"\bskill",
    "Semantic layer": r"semantic", "Context": r"context", "Text-to-SQL": r"text.?to.?sql",
    "dbt": r"\bdbt\b", "Snowflake": r"snowflake", "Databricks": r"databricks", "BigQuery": r"bigquery",
    "Tableau": r"tableau", "Power BI": r"power ?bi", "Looker": r"looker", "Python": r"python",
}
SYSTEM = (r"message was deleted|deleted this message|joined using this group|changed the (?:group|subject)"
          r"|created group|end-to-end encrypted|changed this group|security code changed")
WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MAX_EXPORT_BYTES = 200 * 1024 * 1024

_TS = r"(\d{1,2})[./-](\d{1,2})[./-](\d{2,4}),? (\d{1,2}):(\d{2})(?::(\d{2}))?(?: ?([AaPp])\.? ?[Mm]\.?)?"
IOS = re.compile(r"^\[" + _TS + r"\] ([^:]{1,80}?): (.*)$")        # [8/19/26, 5:47:21 PM] Name: text
ANDROID = re.compile(r"^" + _TS + r" [-–] ([^:]{1,80}?): (.*)$")    # 19/08/2026, 17:47 - Name: text
STAMP_ONLY = re.compile(r"^\[?" + _TS + r"\]?(?: [-–])? ")          # a system line with no author


def read_export(path):
    """Return the chat text from a .txt export or from the .txt inside a .zip export."""
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            txts = [i for i in z.infolist() if i.filename.lower().endswith(".txt")]
            if not txts:
                sys.exit("No .txt chat file inside the zip.")
            info = next((i for i in txts if i.filename.endswith("_chat.txt")), txts[0])
            if info.file_size > MAX_EXPORT_BYTES:
                sys.exit("Chat file in the zip is unexpectedly large; refusing to read it.")
            return z.read(info).decode("utf-8-sig", errors="replace")
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return f.read(MAX_EXPORT_BYTES)


def parse_chat(text, date_order="auto"):
    """Parse iOS or Android WhatsApp exports into a DataFrame [ts (naive), author, msg]."""
    rows = []
    for raw in text.splitlines():
        line = raw.replace("‎", "").replace(" ", " ").replace(" ", " ")
        m = IOS.match(line) or ANDROID.match(line)
        if m:
            rows.append(list(m.groups()))
        elif STAMP_ONLY.match(line):
            continue                      # system line ("X added Y") — no author
        elif rows:
            rows[-1][-1] += "\n" + line   # continuation of a multi-line message
    if not rows:
        sys.exit("No messages recognised — is this a WhatsApp chat export?")

    if date_order == "auto":
        a = [int(r[0]) for r in rows]; b = [int(r[1]) for r in rows]
        date_order = "dmy" if max(a) > 12 else "mdy" if max(b) > 12 else "mdy"
        if max(a) <= 12 and max(b) <= 12:
            print("warning: day/month order is ambiguous; assuming month/day. Use --date-order dmy if wrong.",
                  file=sys.stderr)

    out = []
    for d1, d2, y, hh, mm, ss, ap, author, msg in rows:
        day, month = (int(d1), int(d2)) if date_order == "dmy" else (int(d2), int(d1))
        year = int(y) + (2000 if len(y) == 2 else 0)
        hour = int(hh)
        if ap:
            hour = hour % 12 + (12 if ap.lower() == "p" else 0)
        out.append((pd.Timestamp(year, month, day, hour, int(mm), int(ss or 0)), author.strip(), msg))
    return pd.DataFrame(out, columns=["ts", "author", "msg"])


def demo_chat():
    """A synthetic, obviously fake group chat so the script runs with no data."""
    rnd = random.Random(7)
    people = [f"Member {i}" for i in range(1, 31)]
    weights = [30, 22, 15, 10, 8] + [3] * 10 + [1] * 15
    lines_ = ["Anyone using Claude for dbt docs?", "Evals for agents — what do you use?", "Semantic layer vs text-to-SQL?",
              "Great session yesterday 🙏", "Sharing a link https://example.com/post", "Tableau: keep or kill?",
              "MCP server for Snowflake works nicely", "Thanks! 🙏", "How do you test agents in prod?", "+1"]
    out = []
    for _ in range(600):
        day = pd.Timestamp(2026, 3, 1) + pd.Timedelta(days=rnd.randint(0, 270))
        t = day + pd.Timedelta(hours=rnd.choice([9, 10, 12, 12, 13, 16, 17, 21]), minutes=rnd.randint(0, 59))
        out.append(f"[{t.month}/{t.day}/{t.year % 100}, {t.strftime('%I:%M:%S %p').lstrip('0')}] "
                   f"{rnd.choices(people, weights)[0]}: {rnd.choice(lines_)}")
    return "\n".join(sorted(out, key=lambda l: pd.to_datetime(l[1:l.index(']')], format='%m/%d/%y, %I:%M:%S %p')))


def pct(v, base):
    return round(v / base * 100) if base else 0


def is_emoji(ch):
    o = ord(ch)
    return (o > 0x1F000 and not 0x1F3FB <= o <= 0x1F3FF) or 0x2600 <= o <= 0x27BF


def compute(df, export_tz, community_tz, topics):
    df = df[~(df.msg.str.contains(SYSTEM, case=False) & (df.msg.str.len() < 120))].copy()
    media = df.msg.str.contains("omitted", case=False)
    df["ts"] = df.ts.dt.tz_localize(export_tz, ambiguous="NaT", nonexistent="shift_forward").dt.tz_convert(community_tz)
    df = df.dropna(subset=["ts"])
    low = df.msg.str.lower()
    n = len(df)

    tcount = {k: int(low.str.contains(v, regex=True).sum()) for k, v in topics.items()}
    tcount = {k: v for k, v in tcount.items() if v > 0}
    ttotal = sum(tcount.values())

    df["month"] = df.ts.dt.strftime("%Y-%m")
    months = df.groupby("month").size()
    by_month_topics = {}
    for mo, g in df.groupby("month"):
        l = g.msg.str.lower()
        c = {k: int(l.str.contains(topics[k], regex=True).sum()) for k in tcount}
        s = sum(c.values())
        by_month_topics[mo] = {k: pct(v, s) for k, v in sorted(c.items(), key=lambda kv: -kv[1]) if v}

    hours = df.groupby(df.ts.dt.hour).size()
    days = df.groupby(df.ts.dt.day_name()).size()
    daily = df.groupby(df.ts.dt.date).size().sort_values()
    per_voice = df.author.value_counts()
    emo = collections.Counter(ch for t in df.msg for ch in t if is_emoji(ch))
    domains = df.msg.str.findall(r"https?://(?:www\.)?([^/\s]+)").explode().dropna().value_counts()

    top_overall = max(tcount, key=tcount.get) if tcount else None
    full_months = [m for m in months.index if months[m] >= 0.1 * months.max()]
    shift = None
    if top_overall and full_months:
        lm = full_months[-1]
        lead = next(iter(by_month_topics.get(lm, {})), None)
        if lead and lead != top_overall:
            shift = {"month": lm, "topic": lead, "topic_pct": by_month_topics[lm][lead],
                     "previous_leader": top_overall, "previous_leader_pct": by_month_topics[lm].get(top_overall, 0)}

    first_day = df.ts.min()
    return {
        "period": {"first": str(first_day.date()), "last": str(df.ts.max().date()),
                   "first_month_partial": first_day.day > 1, "community_tz": community_tz},
        "questions_pct": pct(int(df.msg.str.contains(r"\?").sum()), n),
        "links_pct": pct(int(df.msg.str.contains("http").sum()), n),
        "media_pct": pct(int(media.sum()), n),
        "months_pct": {m: pct(int(v), n) for m, v in months.items()},
        "hours_pct": [pct(int(hours.get(h, 0)), n) for h in range(24)],
        "hours_rel": [round(int(hours.get(h, 0)) / int(hours.max()), 3) for h in range(24)],
        "peak_hour": int(hours.idxmax()),
        "weekdays_pct": {d: pct(int(days.get(d, 0)), n) for d in WEEKDAYS},
        "busiest_weekday": days.idxmax(),
        "busiest_day": {"date": str(daily.index[-1]), "pct": pct(int(daily.iloc[-1]), n),
                        "x_typical_day": round(float(daily.iloc[-1] / daily.median()), 1)},
        "topics_pct": {k: pct(v, ttotal) for k, v in sorted(tcount.items(), key=lambda kv: -kv[1])},
        "topics_by_month_pct": by_month_topics,
        "topic_shift": shift,
        "voices": {"top5_pct": pct(int(per_voice.head(5).sum()), n),
                   "one_message_pct": pct(int((per_voice == 1).sum()), len(per_voice))},
        "top_emoji": emo.most_common(1)[0][0] if emo else None,
        "top_domain": domains.index[0] if len(domains) else None,
        "_internal": {"messages": n, "voices": int(len(per_voice)), "topic_mentions": ttotal,
                      "note": "counts for sanity checks only; never put them on screen"},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("export", nargs="?", help="WhatsApp export (.zip or .txt); omit to run the demo")
    ap.add_argument("--export-tz", help="time zone of the phone that exported the chat (IANA name)")
    ap.add_argument("--community-tz", help="time zone the community lives in (IANA name)")
    ap.add_argument("--topics", help="JSON file {topic: regex}; replaces the default topic list")
    ap.add_argument("--date-order", choices=["auto", "dmy", "mdy"], default="auto")
    ap.add_argument("--out", default="stats.json")
    a = ap.parse_args()

    if a.export:
        if not (a.export_tz and a.community_tz):
            ap.error("--export-tz and --community-tz are required with an export")
        text, etz, ctz = read_export(a.export), a.export_tz, a.community_tz
    else:
        print("No export given — running on a synthetic demo chat.\n", file=sys.stderr)
        text, etz, ctz = demo_chat(), "UTC", "UTC"

    topics = json.load(open(a.topics, encoding="utf-8")) if a.topics else DEFAULT_TOPICS
    stats = compute(parse_chat(text, a.date_order), etz, ctz, topics)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in stats.items() if k not in ("topics_by_month_pct", "hours_pct", "hours_rel")},
                     ensure_ascii=False, indent=1))
    print(f"\nWrote {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
