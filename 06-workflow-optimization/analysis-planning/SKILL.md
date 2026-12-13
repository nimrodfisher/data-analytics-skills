---
name: analysis-planning
description: Plan an analysis before touching data by breaking the question into answerable sub-questions, checking data availability, sequencing steps, estimating effort, and logging risks. Use after a request is scoped and before starting work, for multi-step analyses, tight deadlines, uncertain data, or when asked "how would you approach this?" or "how long will this take?"
---

# Analysis Planning

Fifteen minutes of planning prevents days spent answering the wrong question with the wrong data.

## When to use
- A scoped request (see `request-triage`) is ready to start
- The analysis has several steps, uncertain data, or a hard deadline
- Someone asks "how would you approach this?" or "when can I have it?"
- Splitting work across analysts or AI sessions

## Process
1. **Decompose the question**: turn the business question into sub-questions, each answerable with one query or calculation, using the issue-tree approach in `references/scoping_framework.md`. Write the hypothesis each one tests.
2. **Check data**: per sub-question, list tables and mark availability (confirmed / likely / unknown). Unknowns are blockers, so resolve them first. Profile new sources with `programmatic-eda`.
3. **Sequence**: order the work so each output feeds the next. Mark what can run in parallel. Put the riskiest or most decisive sub-question first.
4. **Estimate**: time per step from `references/effort_estimation.md`, plus QA and write-up time (often 30–40% of the total). Compare against the deadline and cut scope, not rigor.
5. **Log risks**: data gaps, approvals, methodology uncertainty, stakeholder availability. Use `references/risks_dependencies.md`.
6. **Write the plan**: `assets/analysis_plan_template.md`; for a stakeholder kickoff, `assets/kickoff_doc_template.md`. Start an assumptions log (`analysis-documentation`).

## Inputs the skill needs
- Required: the scoped question or analysis brief
- Optional: known data sources, deadline, team capacity

## Output
- Analysis plan: sub-questions, data needs, sequence, estimates, risks
- Optional kickoff doc for stakeholder alignment

## Common traps
- Planning analyses instead of decisions: every sub-question should change a conclusion
- Leaving QA and write-up out of the estimate
- Discovering data gaps on day 3 instead of hour 1
- Doing the easy parts first and the decisive part last
