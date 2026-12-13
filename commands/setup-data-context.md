---
description: Create a DATA_CONTEXT.md so Claude knows your tables, metric definitions, and gotchas
argument-hint: "[data files, schema export, or warehouse to profile]"
---
Use the `data-context-setup` skill for: **$ARGUMENTS**

1. Scaffold with `scripts/context_scaffold.py` (data files or `--schema-csv`), or profile the warehouse directly if connected.
2. Ask the user the interview questions in `references/what_to_capture.md`, prioritizing gotchas and metric definitions. Keep it to about 5 questions at a time.
3. Write `DATA_CONTEXT.md` (under ~300 lines) and add `See @DATA_CONTEXT.md for data rules` to CLAUDE.md.
4. Validate with 2–3 known-answer questions and add a gotcha for anything that came out wrong.
