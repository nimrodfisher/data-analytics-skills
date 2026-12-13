---
name: data-storytelling
description: Turn analysis findings into prioritized insights and a story that drives a decision. Use when results are a pile of stats with no clear "so what", when the user asks "what does this mean for us?", needs to prioritize findings, or must structure a presentation, report, or deck around one message (SCR, Before-After-Bridge).
---

# Data Storytelling

Two stages, in order: **synthesize** findings into ranked insights, then **narrate** the top ones as a story. Skip to stage 2 only if the insights are already prioritized.

## When to use
- An analysis has many statistics but no clear "so what"
- Findings need ranking: which ones should the team act on first?
- Stakeholders ask "what does this mean for us?" rather than "what did you find?"
- A deck or report reads like a data dump and needs a storyline
- A decision is pending and the data has to make one clear argument

## Process
**Stage 1: Synthesize**
1. **List findings as facts**: every meaningful trend, comparison, anomaly. No interpretation yet.
2. **So What → Why → Now What**: convert each fact into an insight (business relevance, likeliest explanation, next action). See `references/insight_framework.md`.
3. **Quantify and rank**: give each insight an impact number (order of magnitude is fine) and score impact × confidence × actionability, 1–3 each. See `references/prioritization_guide.md`. Flag contradictions and the data that would resolve them.
4. **Write the insight brief**: top 3–5 insights with impact and confidence, using `assets/insight_brief_template.md`. Stop here if the user only needs the brief.

**Stage 2: Narrate**
5. **One central message**: the single thing the audience should know and do. More than one message means more than one presentation.
6. **Pick a framework**: Situation–Complication–Resolution for problems, Before–After–Bridge for impact. See `references/narrative_frameworks.md`.
7. **Draft with data woven in**: conclusion first, evidence second; round numbers for recall; one visual per story beat with an annotated takeaway. See `references/data_writing_guide.md`.
8. **Hook and call to action**: open with a surprising stat or contrast; close with a decision, owner, and deadline. Assemble in `assets/narrative_template.md`.

## Inputs the skill needs
- Required: the findings (stats, charts, model outputs)
- Required: audience role and the decision they own
- Optional: business goals/OKRs, confidence per finding, format and time limits (5 slides, 1-pager)

## Output
- Insight brief (`assets/insight_brief_template.md`): ranked insights with impact, explanation, recommendation, confidence
- Narrative (`assets/narrative_template.md`): hook, situation, complication, resolution, call to action, with a visual per beat

## Common traps
- Leading with method instead of the answer
- Insights with no number ("significant growth") are observations, not insights
- Presenting a high-impact, low-confidence finding as a conclusion: label it as a hypothesis
- For a 1-page senior summary, hand off to `executive-summary`
