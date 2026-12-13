---
description: Review a SQL query for "runs but wrong" bugs, then cost and performance
argument-hint: "[query, .sql file path, or 'the last query']"
---
Use the `sql-review` skill on: **$ARGUMENTS**

1. State what the query should calculate and its output grain.
2. Run `scripts/sql_lint.py` with the right `--dialect`.
3. Walk `references/ai_sql_traps.md` and run the grain and fan-out tie-out queries if you have database access.
4. Return findings by severity (correctness first), each with a fix, then the corrected, commented query.
