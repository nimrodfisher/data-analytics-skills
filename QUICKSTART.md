# Quick Start

From install to your first trustworthy answer in 5 minutes.

## 1. Install

**Claude Code (full plugin):**

```
/plugin marketplace add nimrodfisher/data-analytics-skills
/plugin install data-analytics@nimrodfisher
```

**Codex, or skills only:**

```bash
git clone https://github.com/nimrodfisher/data-analytics-skills.git
cp -r data-analytics-skills/01-data-quality-validation/programmatic-eda ~/.claude/skills/   # Claude Code
cp -r data-analytics-skills/01-data-quality-validation/programmatic-eda ~/.agents/skills/   # Codex
```

Project-only install: copy into `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex) inside your repo.

## 2. Tell it about your data (once)

```
/data-analytics:setup-data-context ./data/orders.csv ./data/customers.csv
```

This drafts `DATA_CONTEXT.md` with tables, grain, join keys and metric definitions. Fill in the gotchas only you know (test accounts, the real definition of "active"), then commit it. Every skill reads it, so you stop re-explaining your schema.

## 3. Ask a real question

Use a command:

```
/data-analytics:why-did-it-move conversion dropped 14% last week
```

Or just say it: *"Why did conversion drop last week?"* The `metric-movement-explainer` skill activates, checks the data first, decomposes the change by segment and names the driver.

## 4. Check before you share

```
/data-analytics:exec-summary for the VP of Growth
```

This runs `analysis-qa`, then writes a decision-ready summary. For a second opinion, ask: *"Have the analysis-reviewer check this."*

## Common workflows

| Situation | Chain |
|---|---|
| New dataset | `/check-my-data` → analysis skill → `analysis-qa` |
| Metric moved | `/why-did-it-move` → `data-storytelling` → `/exec-summary` |
| Stakeholder request | `/triage` → answer, or `analysis-planning` for bigger asks |
| A/B test | `/plan-experiment` before launch → `ab-test-analysis` after |
| Weekly KPIs | `/weekly-report` → `metric-movement-explainer` on any ⚠️ flag |
| Writing SQL | write it → `/review-sql` (the hook also checks it before it runs) |

All commands start with `/data-analytics:`, shortened here.

## Troubleshooting

- **A skill doesn't trigger:** name it ("use the sql-review skill") or run the matching command.
- **You don't have all the context it asks for:** say so. Skills state their assumptions and continue.
- **The SQL hook is noisy:** set `DATA_ANALYTICS_SQL_GUARD=off`. It never blocks safe queries, it only asks before destructive ones.
- **Scripts:** every script runs a demo with no arguments, for example `python 03-data-analysis-investigation/metric-movement-explainer/scripts/metric_decomposition.py`. They need only `pandas` and `numpy`.

Next: browse the skills in the [README](./README.md#-the-26-skills), or read [STRUCTURE.md](./STRUCTURE.md) to build your own.
