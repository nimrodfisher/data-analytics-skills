# Request Triage Matrix

Ad-hoc requests can eat 50–60% of an analyst's week. Triage decides, in about 5 minutes, *what kind* of request this is and *how much* effort it deserves, before any SQL is written.

## 1. Classify the request

| Type | Signal phrases | Typical effort | Path |
|---|---|---|---|
| **Lookup** | "how many", "what was", "can you pull" | < 1 hour | Answer directly; state the definition used |
| **Recurring** | "every week", "can you send me", same ask twice | 2–8 hours once | Automate → `recurring-report` / dashboard |
| **Diagnostic** | "why did", "what happened", "is this right?" | 0.5–3 days | `metric-movement-explainer` |
| **Decision analysis** | "should we", "what if", "which option" | 1–3 weeks | Full requirements → `analysis-planning` |
| **Exploration** | "look into", "any insights on" | Unbounded | Push back: ask for the decision first |
| **Validation** | "does this number look right?" | 1–4 hours | `sql-review` / `metric-reconciliation` |

## 2. The five questions (ask before starting)

1. **Decision**: What will you do differently depending on the answer?
2. **Audience**: Who sees the result, and in what format?
3. **Definition**: Which metric definition, time window, and population?
4. **Precision**: Is a directional answer today better than an exact one next week?
5. **Deadline**: When is it actually needed, and what happens if it's late?

If question 1 has no answer, the request is exploration. Scope it down or deprioritize it.

## 3. Prioritize

Score each 1–3 and multiply:

| | 1 | 2 | 3 |
|---|---|---|---|
| **Decision value** | Curiosity | Team-level decision | Exec / revenue / customer-facing decision |
| **Urgency** | > 2 weeks | This week | Today, with a real reason |
| **Effort (inverse)** | > 1 week | 1–3 days | < 1 day |

- ≥ 12: do now
- 6–11: schedule
- ≤ 4: offer self-serve, a dashboard link, or decline with a reason

## 4. Fast-answer path (lookups)

For lookups, answer in the same thread:
1. Restate the question as a precise metric (definition, window, filters).
2. Give the number with its source table/dashboard and refresh time.
3. Add one line of context (vs. prior period or target).
4. Offer the next step only if the number is surprising.

## 5. Anti-patterns
- Starting SQL before knowing the decision
- Exact answers to directional questions (a week spent where an hour would do)
- Re-pulling the same data every week instead of automating it
- Silently changing the definition to fit the available data. Say what you changed.
