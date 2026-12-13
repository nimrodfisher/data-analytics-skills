---
name: executive-summary
description: Condense analysis into a decision-ready executive summary and translate technical results into plain business language. Use when someone asks for "the bottom line", a board or leadership brief, a 1-page summary, or when stats like p-values, confidence intervals, or model metrics must be explained to non-analysts without jargon.
---

# Executive Summary

Answer first, numbers attached, decision at the end, no jargon.

## When to use
- A detailed analysis must shrink to 1–2 pages for a senior reader
- An executive asks "what's the bottom line?" and has 10 minutes
- A board deck section summarizes a longer workstream
- Technical output (tests, models, query results) must be understood by a business audience
- Reviewing your own draft for jargon before sending

## Process
1. **Pick the audience persona**: match the reader to `references/stakeholder_personas.md` (what they care about, their vocabulary, their typical questions).
2. **Extract 3–5 decision-relevant insights**: drop interesting-but-not-actionable findings. Each insight carries a number (revenue at risk, users affected, payback). See `references/executive_communication.md`.
3. **Write answer-first**: one-paragraph situation (why this, why now), then each insight as conclusion → evidence → detail. See `references/pyramid_principle_guide.md`.
4. **Translate the technical parts**: swap stats language for business equivalents using `references/translation_pattern_library.md` (e.g., "p < 0.05" → "very unlikely to be random chance"). Use `references/metaphor_bank.md` for hard concepts. Keep the technical version in an appendix.
5. **Check readability**: run `scripts/jargon_detector.py` and `scripts/readability_scorer.py` on the draft. Target grade ≤ 10 for executives.
6. **Recommendations and decision block**: each recommendation says what, who, expected outcome, by when. End with the explicit decision needed, the cost, the expected return, and the deadline. Assemble in `assets/executive_summary_template.md` (or `assets/translation_template.md` for a side-by-side technical/business version).

## Inputs the skill needs
- Required: the full analysis or findings
- Required: who the reader is and what they decide
- Optional: quantified impact per finding, recommended actions, length limit

## Output
- 1–2 page summary (`assets/executive_summary_template.md`): situation, insights with impact, recommendations, decision needed
- Optional parallel technical/business translation (`assets/translation_template.md`)
- Jargon and readability report, before and after

## Common traps
- Burying the conclusion at the end of a paragraph
- Hedge words ("may", "potentially", "somewhat"): state confidence once, explicitly
- Vague recommendations ("improve onboarding") with no owner or date
- Dropping caveats entirely: keep the one limitation that could change the decision
