---
name: analysis-documentation
description: Document an analysis end to end, from the assumptions log while working, to a reproducible write-up when done, to a retrospective afterwards. Use when finalizing or handing off an analysis, archiving recurring work, tracking analytical assumptions and decisions for audit, or capturing lessons learned after a project.
---

# Analysis Documentation

Covers the full life of an analysis. Use the part that fits the moment:

| Moment | Part | Artifact |
|---|---|---|
| While working | Assumptions log | `assets/assumptions_log_template.md` |
| When done | Analysis write-up | `assets/analysis_doc_template.md` |
| After delivery | Retrospective | `assets/retrospective_template.md` |

## When to use
- Starting an analysis with real scope, method, or data-quality choices (log assumptions)
- Finalizing, handing off, or archiving an analysis so it can be rerun
- Preparing for peer review, audit, or a regulated environment
- After a project ends, or goes wrong, to capture what to repeat or fix

## Process
1. **Log assumptions as you go**: start a log with `scripts/assumptions_tracker.py`. Record data, business-logic, and statistical assumptions, each with rationale and confidence (H/M/L). See `references/assumption_categories.md`. Run `scripts/assumptions_tracker.py --report` to list high-impact, low-confidence assumptions that need validating.
2. **Calibrate the write-up to the reader**: technical, business, or both (tiered). See `references/audience_depth_guide.md`.
3. **Write context and data**: the business question, who asked, the decision it informs. For each source: table, date range, row count, filters, known issues.
4. **Write method and results**: the approach, tool versions, key decisions and alternatives (link the assumptions log), then results in order of importance with captioned visuals.
5. **Make it reproducible**: data access, environment, execution order. Someone else should be able to rerun it. Assemble in `assets/analysis_doc_template.md`.
6. **Run a retrospective (larger projects)**: within a week of delivery, time-boxed. Use `references/retro_frameworks.md` (Start/Stop/Continue or 4Ls) and compare plan vs. actual. Apply 5-whys to problems. Fill `assets/retrospective_template.md`.
7. **Keep reusable learnings**: decide where each learning lives (template, checklist, team norm) via `references/learning_capture.md`, and log it in `assets/learnings_log_template.md`.

## Inputs the skill needs
- Required: business question and the decision it informs
- Required: final code (SQL/Python/notebook) and outputs
- Optional: data source details, methodological choices, stakeholder-defined rules, original plan (for the retro)

## Output
- Assumptions log (JSON + `assumptions_log_template.md`) with critical assumptions flagged
- Analysis document covering context, data, method, results, and reproducibility
- Retrospective with action owners, plus learnings-log entries

## Common traps
- Writing assumptions down after the fact. Log them when the choice is made.
- Documentation that explains what was done but not why alternatives were rejected
- "Reproducible" docs that rely on a local file path or an undocumented filter
