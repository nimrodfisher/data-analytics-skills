# Changelog

## v2.0.0 (December 2026)

The library is now a Claude Code plugin, rebuilt around what analysts actually struggle with: AI SQL that runs but is wrong, "why did this metric move?", ad-hoc request overload, and re-explaining your schema every session.

### Install as a plugin

```
/plugin marketplace add nimrodfisher/data-analytics-skills
/plugin install data-analytics@nimrodfisher
```

Copying skill folders still works for Codex and other Agent Skills clients.

### New

- **8 workflow commands**: `/data-analytics:why-did-it-move`, `check-my-data`, `review-sql`, `exec-summary`, `setup-data-context`, `plan-experiment`, `weekly-report`, `triage`.
- **SQL guardrail hook**: checks SQL before Claude runs it (CLI clients and database MCP tools). Asks before destructive statements and warns on correctness traps. Fail-open; disable with `DATA_ANALYTICS_SQL_GUARD=off`.
- **Session check hook**: tells Claude whether a `DATA_CONTEXT.md` exists.
- **`analysis-reviewer` agent**: independent review with a SHIP / SHIP WITH CAVEATS / FIX FIRST verdict.
- **Analyst output style**: answer first, SQL receipt, definitions, confidence.
- **New skills**: `experiment-design` (sample size, MDE, duration, decision rules) and `recurring-report` (WoW/YoY/target tables with anomaly flags).
- **New scripts**: `metric_decomposition.py` (mix vs. rate, volume vs. value), dependency-free `sql_lint.py` (19 "runs but wrong" rules), `context_scaffold.py`, `sample_size_calculator.py`, `period_comparison.py`.

### Changed

- 31 skills consolidated into **26**. Overlapping skills were merged; nothing was dropped.
- Every `SKILL.md` follows one standard: trigger-rich description, script-backed process, inputs, output and **Common traps**.
- Skill docs now describe only what the scripts actually do; wrong flags and missing files were fixed.
- `validate_skills.py` now also checks that names match folders, description length, referenced files and script flags. A GitHub Action runs it on every push.
- New README, quick start, banner and skill map.

### Fixed

- `cohort_builder.py`: crash on monthly cohorts and weekly cohorts starting on Tuesday.
- Scripts work on pandas 3.

### Renamed and merged skills

If you installed skills by copying folders, replace the old ones:

| Old skill(s) | Now |
|---|---|
| `root-cause-investigation` | `metric-movement-explainer` |
| `query-validation` | `sql-review` |
| `stakeholder-requirements-gathering` | `request-triage` |
| `context-packager` | `data-context-setup` |
| `insight-synthesis`, `data-narrative-builder` | `data-storytelling` |
| `executive-summary-generator`, `technical-to-business-translator` | `executive-summary` |
| `analysis-qa-checklist`, `peer-review-template` | `analysis-qa` |
| `analysis-documentation`, `analysis-assumptions-log`, `analysis-retrospective` | `analysis-documentation` |
| `data-catalog-entry`, `schema-mapper` | `data-dictionary` |
| `methodology-explainer`, `sql-to-business-logic` | `explain-methodology` |

## v1.2.0 (September 2026)

31 portable skills in 6 categories, with Codex support.
