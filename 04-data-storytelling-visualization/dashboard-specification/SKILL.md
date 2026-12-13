---
name: dashboard-specification
description: Write a dashboard spec before anyone builds it, covering purpose, users, metric hierarchy, layout, filters, drill-downs, data sources, and success criteria. Use when planning a new dashboard, redesigning one nobody uses, aligning stakeholders on what a dashboard should show, or handing requirements to a BI developer (Tableau, Looker, Power BI, Metabase).
---

# Dashboard Specification

Most dashboards fail because nobody wrote down which decision they serve. One sentence of purpose saves weeks of rebuilds.

## When to use
- A new dashboard needs a clear brief before development
- An existing dashboard is confusing or unused and needs a redesign
- Stakeholders disagree on what it should show
- Handing off to a BI developer without rounds of Q&A

## Process
1. **One-sentence purpose**: "This dashboard helps [audience] answer [question] so they can [decision]." If it doesn't fit one sentence, split the dashboard. See `references/dashboard_design_principles.md`.
2. **Profile users**: per audience: visit frequency, the question they come with, technical comfort. Different needs usually mean different dashboards, not more filters.
3. **Metric hierarchy**: 3–5 hero KPIs (with comparison and target), supporting metrics, then detail. More than 10–12 metrics means it's doing too much. Use agreed definitions (`semantic-model-builder`).
4. **Layout**: hero numbers → trends → breakdowns → detail table, most important in the top-left. Sketch a wireframe. Patterns in `references/dashboard_requirements_guide.md`.
5. **Interactivity**: global filters, drill paths, tooltips. Justify each one; every filter is a chance to misread.
6. **Data and success criteria**: per metric: source, logic, refresh frequency, owner. Define success (weekly active viewers, ad-hoc requests reduced). Fill `assets/dashboard_spec_template.md`.

## Inputs the skill needs
- Required: the business question and primary audience
- Required: candidate metrics (rough list is fine)
- Optional: data sources and refresh schedules, BI tool, branding, existing dashboard to replace

## Output
- Dashboard spec: purpose, users, metric hierarchy, wireframe, interactivity, data sources, success criteria

## Common traps
- "Show everything" dashboards with no purpose
- KPIs without comparison (vs. target or prior period), so a number means nothing alone
- Filters standing in for separate audiences' needs
- No owner or refresh SLA, so it goes stale silently
