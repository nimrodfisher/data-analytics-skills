---
description: Turn analysis findings into a QA-checked, decision-ready executive summary
argument-hint: "[audience, e.g. 'for the CFO'] (uses findings from this conversation or a file)"
---
Create an executive summary of the findings in this conversation (or the file named here): **$ARGUMENTS**

1. Use the `data-storytelling` skill (stage 1) to rank findings into the top 3–5 insights with impact and confidence.
2. Use the `executive-summary` skill to write it answer-first for the stated audience: situation, insights with numbers, recommendations with owners, and the decision needed.
3. Run the self-QA mode of the `analysis-qa` skill on every number in the draft before showing it.
4. Return the summary, plus one line listing any number you couldn't verify.
