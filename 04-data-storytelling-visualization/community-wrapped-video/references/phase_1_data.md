# Phase 1: Data

## Run

```bash
pip install pandas            # the only dependency
python3 -I scripts/wrapped_stats.py                  # optional: demo run on a synthetic chat
# .zip or .txt export; a zip is read in memory, never extracted
python3 -I scripts/wrapped_stats.py EXPORT.zip \
  --export-tz Europe/London --community-tz America/New_York \
  --topics topics.json --out stats.json
```

The parser reads iPhone and Android exports in any locale. If day/month order is ambiguous it warns and assumes month/day; pass `--date-order dmy` for Europe/Israel-style dates.

`--topics` is optional. Without it a default data/AI topic list is used. For a non-data community, or for Hebrew/other-language chats, write `topics.json` (`{"Topic": "regex|alt|עברית"}`) from what you see in the chat. Copy `assets/topics_example.json` as a start, skim ~50 messages, and add the 8–15 recurring subjects. Matching is per message, so one message can count for several topics.

## What `stats.json` holds

| Key | Meaning | Scene |
|---|---|---|
| `questions_pct` | % of messages containing "?" | Questions |
| `months_pct` | % of messages per month | Busiest month |
| `hours_rel`, `peak_hour` | hourly shape (0–1), busiest hour, community time | Clock |
| `weekdays_pct` | % per weekday | Weekdays |
| `topics_pct` | each topic's share of all topic mentions | Top topics |
| `topic_shift` | a different topic led the latest full month | Plot twist |
| `busiest_day` | date, % of all messages, × a typical day | Busiest day |
| `voices.one_message_pct` | % of posters who posted exactly once | Voices |
| `top_emoji`, `top_domain` | most-used emoji / link domain | Emoji |
| `_internal` | raw counts, **never on screen** | — |

## Sanity checks (do them, then tell the user only what matters)

- First/last date match what the user expects? If the first month is partial, the script flags it and the chart notes it.
- Peak hour plausible for the community? If it's 03:00, the export time zone is probably wrong.
- Topic list: no topic matching a common word by accident (e.g. `\bai\b` catches "said" in some languages; use word boundaries).
- If `_internal.messages` < ~150, warn the user that the percentages rest on a small sample.

## Read the chat for the human lines

Open the busiest day's messages and the top 2–3 topic threads (`grep` the date or keywords). Draft, from what you actually read:
- `captions.busiest_day`: what happened that day, in ≤ 10 words.
- `captions.debate`: a recurring disagreement, if any. `subject`, `question`, two sides.
Don't quote anyone, and don't name anyone.
