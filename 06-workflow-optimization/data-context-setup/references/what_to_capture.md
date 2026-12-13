# What to Capture in a Data Context File

AI writes plausible but wrong SQL when it lacks *your* business rules. Schema alone isn't enough: Claude can see column names, but not that `amount` is in cents or that test accounts pollute `orders`. A good context file is short, specific, and tells Claude how not to be wrong.

## Priority order (most value per line first)

1. **Gotchas**: things that silently make numbers wrong. Highest value; most teams never write them down.
   - Units (cents, thousands), currencies, time zones
   - Test, internal, and bot rows and how to exclude them
   - Soft deletes, status values that mean "real"
   - Schema or definition changes over time ("before 2024-03 ...")
   - Known duplicates, late-arriving data
2. **Metric definitions**: the agreed SQL or formula, date column, inclusions and exclusions. If a semantic layer or dbt metrics exist, point to them instead of duplicating.
3. **Grain and keys**: one line per table: "one row per X". This prevents most fan-out bugs.
4. **Join paths**: which key joins to which, and the cardinality.
5. **Trusted numbers**: a few published figures (finance close, board deck) for tie-out.
6. **Business paragraph**: what the company sells, to whom, the fiscal calendar, the reporting time zone.
7. **Column details**: only for ambiguous columns. Don't document `created_at`.

## Where to put it

| Setup | Location |
|---|---|
| Claude Code project | `DATA_CONTEXT.md` in the repo, referenced from `CLAUDE.md` with `See @DATA_CONTEXT.md` |
| Many domains | One file per domain (`context/finance.md`, `context/product.md`), indexed in `CLAUDE.md` |
| Claude.ai / Projects | Upload as project knowledge |
| One-off session | Bundle with `scripts/context_bundler.py` |

## Size budget
- Aim for **under 300 lines** in the main file. Claude reads it every session, and long files dilute attention.
- Move long column dictionaries to a linked file that is loaded only when needed.
- Check size with `scripts/token_counter.py`.

## Keeping it current
- Add a gotcha every time a number turns out wrong. That is the best maintenance trigger.
- Review when the schema or a metric definition changes (tie it to dbt PRs).
- Date the trusted numbers.
- Quality check: `references/context_quality_rubric.md` (score ≥ 7/10).

## Interview questions for the data owner
1. What does one row in this table represent?
2. Which rows should almost always be excluded?
3. Which column do you use for the date, and in what time zone?
4. What's the most common mistake new analysts make with this data?
5. What's one number you trust that I can check my query against?
