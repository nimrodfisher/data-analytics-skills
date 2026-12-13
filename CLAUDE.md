# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A library of 26 reusable analytical skill definitions for Claude, organized into 6 categories. Skills are Markdown-based instruction sets with optional Python utilities. This is a documentation + reference library, not a deployable application.

## Validation

```bash
python validate_skills.py
```

Errors on: missing `SKILL.md` or frontmatter, `name` not equal to the folder, description empty or over 1024 chars, missing core sections (`## When to use`, `## Process`, `## Inputs the skill needs`, `## Output`), referenced `scripts/`/`references/`/`assets/` files that don't exist, and `--flags` shown next to a script that the script doesn't define. Warns on missing `## Common traps`, thin descriptions, and SKILL.md over 80 lines (`--strict` fails on warnings). CI runs it via `.github/workflows/validate.yml`. Run it after adding or changing any `SKILL.md`.

## Running Python utility scripts

Each skill's `scripts/` folder contains standalone CLI tools. All accept `--input` or similar flags; most run with synthetic demo data when called without args.

```bash
python 01-data-quality-validation/programmatic-eda/scripts/data_overview.py --input data.csv
python 03-data-analysis-investigation/ab-test-analysis/scripts/ab_test_analyzer.py --control-n 5000 --control-conv 480 --treatment-n 5100 --treatment-conv 530
```

## Architecture

### Skill structure (every skill follows this pattern)

```
<NN-category>/<skill-name>/
├── SKILL.md          # Required. YAML frontmatter + 4 mandatory sections
├── scripts/          # Optional. Standalone Python CLI utilities
├── references/       # Optional. Frameworks, glossaries, anti-patterns
└── assets/           # Optional. Output templates (Markdown, YAML, HTML)
```

### Claude Code plugin

The repo root is also a Claude Code plugin (`data-analytics`) and its own marketplace (`nimrodfisher`):

```
.claude-plugin/plugin.json       # manifest; "skills" lists the six NN-category folders
.claude-plugin/marketplace.json  # /plugin marketplace add nimrodfisher/data-analytics-skills
commands/                        # workflow slash commands (/data-analytics:why-did-it-move, ...)
agents/analysis-reviewer.md      # independent reviewer subagent
output-styles/analyst.md         # answer-first, SQL receipt, confidence
hooks/hooks.json                 # PreToolUse SQL guardrail + SessionStart data-context check
hooks/sql_guard.py               # reuses sql-review/scripts/sql_lint.py; fail-open
```

- Validate with `claude plugin validate .` after changing any of these (and `python validate_skills.py` for skills).
- A new skill folder inside an existing category is picked up automatically; a new category folder must be added to `skills` in `plugin.json`.
- Hooks must stay fail-open (always exit 0) and stdlib-only; `sql_lint.py` is imported by the hook, so keep its `lint_sql()` signature stable.

### Category organization

| # | Category | Skills |
|---|---|---|
| 01 | data-quality-validation | programmatic-eda, data-quality-audit, sql-review |
| 02 | documentation-knowledge | semantic-model-builder, analysis-documentation, data-dictionary, metric-reconciliation |
| 03 | data-analysis-investigation | cohort-analysis, segmentation-analysis, funnel-analysis, time-series-analysis, metric-movement-explainer, experiment-design, ab-test-analysis, business-metrics-calculator |
| 04 | data-storytelling-visualization | data-storytelling, visualization-builder, executive-summary, recurring-report, dashboard-specification |
| 05 | stakeholder-communication | request-triage, analysis-qa, explain-methodology, impact-quantification |
| 06 | workflow-optimization | analysis-planning, data-context-setup |

### Common skill chains

- **New dataset**: `programmatic-eda` → `data-quality-audit` → analysis skills
- **Metric definition**: `semantic-model-builder` → `analysis-documentation`
- **Delivering findings**: `data-storytelling` → `executive-summary`
- **Any analysis**: `analysis-qa` + `analysis-documentation` (assumptions log) as quality gates

## Conventions

### SKILL.md format

```markdown
---
name: skill-name            # must equal the directory name
description: What it does + when to use it, with the phrases a user would actually say ("why did X drop?", "is this significant?"). This is what makes the skill trigger.
---

# Skill Title

One or two lines: what problem this solves.

## When to use
## Process
## Inputs the skill needs
## Output
## Common traps
```

- The four core sections are mandatory (checked by the validator); `## Common traps` is the house standard.
- Process: 6–7 numbered steps, each naming the exact script command or reference file it uses.
- Keep SKILL.md under ~50 lines; put depth in `references/` (one level deep, linked directly from SKILL.md).
- Only describe what scripts actually do. Every referenced file and CLI flag must exist.
- Point to sibling skills by name in backticks (e.g. `metric-movement-explainer`) for hand-offs.

### Python scripts

- Standalone CLI tools using `argparse`; no frameworks
- Dependencies: only `pandas`, `numpy`, and stdlib (`re`, `json`, `math`, `argparse`)
- Pattern: core function(s) + `main()` that runs a demo when called without real args
- Input: CSV/Parquet/Excel. Output: formatted stdout + optional file save
- No scipy, scikit-learn, or external stats packages — implement statistical tests directly

### Asset templates

- Markdown templates use `[REQUIRED]` and `[OPTIONAL]` placeholders
- YAML definitions follow dbt Semantic Layer conventions (see `02-documentation-knowledge/semantic-model-builder/assets/metric_definition.yaml`)
- HTML templates: self-contained with inline styles (used for heatmaps)

### Naming

- Category dirs: `NN-category-name/` (numeric prefix preserves order)
- Skill dirs and files: `kebab-case` for dirs, `snake_case.py` / `snake_case.md` for files

## Exemplar skill

`03-data-analysis-investigation/metric-movement-explainer/` and `01-data-quality-validation/sql-review/` show the current standard: trigger-rich description, script-backed process, focused references, and common traps.
