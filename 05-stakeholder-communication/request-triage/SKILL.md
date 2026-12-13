---
name: request-triage
description: Triage and scope incoming data requests by classifying them (lookup, recurring, diagnostic, decision, exploration), asking the five questions that matter, prioritizing, and either answering fast or producing a scoped brief. Use when a stakeholder sends a vague or ad-hoc ask ("can you look into X?", "quick question", "can you pull..."), when scoping a new analysis, or when the request queue needs prioritizing.
---

# Request Triage

Most wasted analyst time starts with a request nobody scoped. Spend 5 minutes deciding what kind of request this is before writing any SQL.

## When to use
- A stakeholder sends an ad-hoc or vague request
- Scoping a new analysis project and agreeing on what "done" looks like
- Deciding what to work on first from a queue of requests
- The same request keeps coming back (an automation candidate)
- Multiple stakeholders want different things from one analysis

## Process
1. **Classify**: lookup, recurring, diagnostic, decision analysis, exploration, or validation. Use `references/request_triage_matrix.md` (section 1) and route accordingly.
2. **Ask the five questions**: decision, audience, definition, precision, deadline. No decision behind it means exploration: scope it down. Use `assets/reply_templates.md` → "Clarify before starting".
3. **Prioritize**: score decision value × urgency × effort (section 3 of the matrix). Do now, schedule, or redirect to self-serve.
4. **Lookups: answer fast**: restate as a precise metric, give the number with definition, source, and freshness, plus one line of context. Use the "Quick answer" template.
5. **Bigger requests: run the intake interview**: use `assets/interview_guide.md`. Classify the decision (strategic, operational, tactical) with `references/decision_maker_framework.md` to calibrate rigor. Resolve ambiguity with `references/elicitation_techniques.md` (5-whys, scenario walkthrough, MoSCoW).
6. **Write it down and get sign-off**: `assets/requirements_doc_template.md` (question, success criteria, in/out of scope, data, timeline). Once confirmed, turn it into `assets/analysis_brief_template.md`, then hand off to `analysis-planning`.

## Inputs the skill needs
- Required: the request as received (however vague)
- Optional: requester role, other stakeholders, deadline, related past requests or dashboards

## Output
- Classification and priority score with a recommended path
- A ready-to-send reply (clarifying questions, quick answer, scope proposal, redirect, or deferral)
- For larger asks: signed-off requirements doc and analysis brief

## Common traps
- Answering the literal question instead of the decision behind it
- Spending a week on precision when a directional answer today was enough
- Silently swapping the metric definition to fit the data you have
- Re-running the same request every week instead of proposing automation
