<div align="center">

<img src="./assets/banner.svg" alt="data-analytics-skills: make Claude a data analyst you can trust" width="100%">

<br>

[![skills](https://img.shields.io/badge/skills-26-141619?style=flat-square&labelColor=141619&color=D4F23A)](#-the-26-skills)
[![plugin](https://img.shields.io/badge/claude_code-plugin-141619?style=flat-square&labelColor=141619&color=D4F23A)](#-install)
[![codex](https://img.shields.io/badge/works_in-Codex-141619?style=flat-square&labelColor=141619&color=D4F23A)](#-install)
[![license](https://img.shields.io/badge/license-MIT-141619?style=flat-square&labelColor=141619&color=D4F23A)](./LICENSE)
[![stars](https://img.shields.io/github/stars/nimrodfisher/data-analytics-skills?style=flat-square&labelColor=141619&color=D4F23A)](https://github.com/nimrodfisher/data-analytics-skills/stargazers)

**Data analysis skills for Claude Code and Codex: check the data, explain why metrics move, catch SQL that runs but is wrong, and turn findings into decisions.**

</div>

---

## The problem

AI writes SQL fast. Getting a **number you can defend** is the hard part. The query runs, the chart looks fine, and the join quietly doubled revenue. Then a stakeholder asks *"why did conversion drop?"* and you need an answer by noon.

This repo gives Claude and Codex the analyst judgment that generic AI tools skip: definitions first, data checks before conclusions, decomposed drivers instead of guesses, and a reviewer that tries to break the result before your VP does.

## ⚡ Install

**Claude Code (recommended, full plugin):**

```
/plugin marketplace add nimrodfisher/data-analytics-skills
/plugin install data-analytics@nimrodfisher
```

You get all 26 skills, 8 workflow commands, the SQL guardrail hook, a reviewer agent and an analyst output style.

**Codex, or skills only:** copy the skill folders you want.

```bash
git clone https://github.com/nimrodfisher/data-analytics-skills.git
cp -r data-analytics-skills/03-data-analysis-investigation/metric-movement-explainer ~/.claude/skills/   # Claude Code
cp -r data-analytics-skills/03-data-analysis-investigation/metric-movement-explainer ~/.agents/skills/   # Codex
```

Skills use the open Agent Skills format (`SKILL.md`), so they also work in other compatible agents. First time? [QUICKSTART.md](./QUICKSTART.md) takes 5 minutes.

## 🎯 What people use it for

| You hear... | Run | What happens |
|---|---|---|
| "Why did revenue / conversion drop?" | `/data-analytics:why-did-it-move` | Rules out data issues, splits the change into mix vs. rate by segment, names the driver with its share of the change |
| "Can I trust this query?" | `/data-analytics:review-sql` | Flags fan-out joins, NULL traps, LEFT JOINs turned INNER, date-boundary bugs, average-of-ratios |
| "Here's a new dataset" | `/data-analytics:check-my-data` | Profiles the data and scores quality before anyone builds on it |
| "Quick question..." (it never is) | `/data-analytics:triage` | Classifies the request, answers lookups fast, scopes the rest |
| "Should we A/B test this?" | `/data-analytics:plan-experiment` | Sample size, duration, guardrails and decision rules, before launch |
| "Send me the weekly numbers" | `/data-analytics:weekly-report` | WoW / YoY / vs. target table, anomaly flags, what changed and why |
| "Give me the summary for leadership" | `/data-analytics:exec-summary` | QA-checked, decision-ready summary for a named audience |
| "Claude doesn't know our tables" | `/data-analytics:setup-data-context` | Drafts a `DATA_CONTEXT.md` with tables, metric definitions and gotchas, loaded every session |

No command needed either: describe the task in plain words and the right skill activates.

## 🔍 Example: SQL that runs but is wrong

```sql
SELECT o.customer_id, SUM(o.amount) AS revenue
FROM orders o
LEFT JOIN refunds r ON r.order_id = o.id
WHERE r.status = 'approved'
  AND o.created_at BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY 1
```

It runs. It returns plausible numbers. It is wrong twice. `sql-review` (and the plugin's hook, before the query even reaches your warehouse) says:

```
[WARN ] left-join-filtered  WHERE filters on 'r.status' from a LEFT JOIN: rows with no match are dropped (acts as INNER JOIN)
[WARN ] between-dates       BETWEEN with date literals on a timestamp column excludes most of the end date
[INFO ] join-fanout         Aggregation after a JOIN: confirm the joined table is unique on the join key
[INFO ] hardcoded-dates     Hardcoded dates 2026-11-01, 2026-11-30: confirm the time zone and that the period is complete
```

And for *"why did conversion drop?"*, `metric-movement-explainer` decomposes the change instead of guessing:

```
Metric: 0.04133 -> 0.03543  (change -0.005902, -14.3%)
  mix_effect     -0.005244  (89% of change)
  rate_effect    -0.0006577  (11% of change)
Headline: 'paid_social' explains 71% of the change, mostly via mix effect.
```

Translation: no channel got worse. Low-converting paid social traffic doubled its share. That's a very different conversation than "conversion is broken".

## 🧩 What's in the plugin

| Part | What it does |
|---|---|
| **26 skills** | The analyst playbooks below, with tested Python helpers (pandas + numpy only) |
| **8 commands** | The workflows in the table above, under `/data-analytics:` |
| **SQL guardrail hook** | Checks SQL before Claude runs it (psql, bq, snowsql, duckdb… and database MCP tools). Asks before destructive statements, warns on correctness traps. Never blocks a safe query. Turn off with `DATA_ANALYTICS_SQL_GUARD=off` |
| **Session check** | At session start, tells Claude whether a `DATA_CONTEXT.md` exists so it stops re-asking about your schema |
| **`analysis-reviewer` agent** | An independent skeptic: re-derives key numbers, hunts fan-out and wrong denominators, returns **SHIP / SHIP WITH CAVEATS / FIX FIRST** |
| **Analyst output style** | Answer first, the SQL behind every number, definitions, a confidence level, short caveats. Pick it under Output style in `/config` |

## 📚 The 26 skills

<img src="./skill-map.svg" alt="Skill map: 26 data analytics skills grouped into 6 jobs" width="100%">

<details>
<summary><b>🔍 01 &nbsp;·&nbsp; Data Quality & Validation</b> &nbsp;&nbsp; <code>3 skills</code></summary>
<br>

*Foundation — start here whenever you're working with new data.*

| Skill | What it does |
|-------|-------------|
| **[programmatic-eda](01-data-quality-validation/programmatic-eda/)** | Systematic exploratory data analysis with automated sanity checks |
| **[data-quality-audit](01-data-quality-validation/data-quality-audit/)** | Comprehensive quality assessment against business rules and schema |
| **[sql-review](01-data-quality-validation/sql-review/)** | Catch SQL that runs but returns wrong numbers (fan-out, grain, date and NULL traps) |

</details>

<details>
<summary><b>📝 02 &nbsp;·&nbsp; Documentation & Knowledge</b> &nbsp;&nbsp; <code>4 skills</code></summary>
<br>

*Build reusable context so you never explain the same thing twice.*

| Skill | What it does |
|-------|-------------|
| **[semantic-model-builder](02-documentation-knowledge/semantic-model-builder/)** | Create a shared semantic layer for key metrics and dimensions |
| **[analysis-documentation](02-documentation-knowledge/analysis-documentation/)** | Assumptions log, reproducible write-up, and retrospective |
| **[data-dictionary](02-documentation-knowledge/data-dictionary/)** | Table/column documentation and source-to-target schema mapping |
| **[metric-reconciliation](02-documentation-knowledge/metric-reconciliation/)** | Trace and resolve discrepancies when metric sources disagree |

</details>

<details>
<summary><b>📊 03 &nbsp;·&nbsp; Data Analysis & Investigation</b> &nbsp;&nbsp; <code>8 skills</code></summary>
<br>

*Core workflows for the analytical heavy lifting.*

| Skill | What it does |
|-------|-------------|
| **[cohort-analysis](03-data-analysis-investigation/cohort-analysis/)** | Time-based cohort tracking with retention curves |
| **[segmentation-analysis](03-data-analysis-investigation/segmentation-analysis/)** | Customer/user segmentation with actionable profiles |
| **[funnel-analysis](03-data-analysis-investigation/funnel-analysis/)** | Conversion funnel with drop-off root-cause |
| **[time-series-analysis](03-data-analysis-investigation/time-series-analysis/)** | Trend detection, seasonality, and forecasting |
| **[metric-movement-explainer](03-data-analysis-investigation/metric-movement-explainer/)** | Explain why a metric moved: mix vs. rate, volume vs. value, segment contributions |
| **[experiment-design](03-data-analysis-investigation/experiment-design/)** | Plan A/B tests: metrics, sample size, MDE, duration, decision rules |
| **[ab-test-analysis](03-data-analysis-investigation/ab-test-analysis/)** | Rigorous experiment analysis with significance testing |
| **[business-metrics-calculator](03-data-analysis-investigation/business-metrics-calculator/)** | Standard business metric calculation with benchmarks |

</details>

<details>
<summary><b>🎨 04 &nbsp;·&nbsp; Data Storytelling & Visualization</b> &nbsp;&nbsp; <code>5 skills</code></summary>
<br>

*Turn raw findings into insights that drive decisions.*

| Skill | What it does |
|-------|-------------|
| **[data-storytelling](04-data-storytelling-visualization/data-storytelling/)** | Prioritize findings into insights and build a story that drives a decision |
| **[visualization-builder](04-data-storytelling-visualization/visualization-builder/)** | Chart type selection, design guidance, and spec generation |
| **[executive-summary](04-data-storytelling-visualization/executive-summary/)** | Decision-ready summaries in plain, jargon-free business language |
| **[recurring-report](04-data-storytelling-visualization/recurring-report/)** | Weekly/monthly KPI reports with WoW/YoY tables and anomaly flags |
| **[dashboard-specification](04-data-storytelling-visualization/dashboard-specification/)** | Full dashboard requirements with metrics and layout |

</details>

<details>
<summary><b>🤝 05 &nbsp;·&nbsp; Stakeholder Communication</b> &nbsp;&nbsp; <code>4 skills</code></summary>
<br>

*Bridge the gap between technical depth and business understanding.*

| Skill | What it does |
|-------|-------------|
| **[request-triage](05-stakeholder-communication/request-triage/)** | Classify, scope, and prioritize ad-hoc data requests; answer lookups fast |
| **[analysis-qa](05-stakeholder-communication/analysis-qa/)** | Pre-delivery QA of your own work or structured peer review |
| **[explain-methodology](05-stakeholder-communication/explain-methodology/)** | Explain a method or a SQL query in plain language |
| **[impact-quantification](05-stakeholder-communication/impact-quantification/)** | Estimate and frame the business impact of findings |

</details>

<details>
<summary><b>⚙️ 06 &nbsp;·&nbsp; Workflow Optimization</b> &nbsp;&nbsp; <code>2 skills</code></summary>
<br>

*Work smarter across every project.*

| Skill | What it does |
|-------|-------------|
| **[analysis-planning](06-workflow-optimization/analysis-planning/)** | Structure the approach before diving in |
| **[data-context-setup](06-workflow-optimization/data-context-setup/)** | Scaffold a DATA_CONTEXT.md so Claude knows your tables, metrics, and gotchas |

</details>

## 🧭 Start here

| You are... | Start with |
|---|---|
| **Data / BI analyst** drowning in ad-hoc asks | `/data-analytics:triage` → `metric-movement-explainer` → `executive-summary` |
| **Analytics engineer** who owns the definitions | `data-context-setup` → `semantic-model-builder` → `sql-review` |
| **Product analyst / data scientist** running tests | `experiment-design` → `ab-test-analysis` → `funnel-analysis` |
| **Data lead** who reviews others' work | `analysis-qa` + the `analysis-reviewer` agent |
| **New to a dataset** | `programmatic-eda` → `data-quality-audit` |

## 🧠 Make it know your data

Generic AI is generic because it doesn't know that `orders` has test accounts or that "active" means 2+ sessions. Run `/data-analytics:setup-data-context` once. It drafts a `DATA_CONTEXT.md` at your project root with tables, grain, join keys, metric definitions and known gotchas. Fill in what only you know, commit it, and every skill uses it.

## How the skills work

1. **Ask for the minimum context**: only what's needed to start.
2. **Run a structured workflow**: the same steps an experienced analyst follows, with scripts where math matters.
3. **Surface assumptions**: anything uncertain is flagged, not silently assumed.
4. **Deliver a consistent output**: templates you can share or iterate on.

Every skill ends with **Common traps**, the mistakes that make analysis wrong in practice. See [STRUCTURE.md](./STRUCTURE.md) to build your own.

---

## Built by Nimrod Fisher

I'm a data person who builds AI systems: 12 years in data and analytics, now helping data teams at companies like Elementor, Gong and Artlist work with AI agents. These skills come from that work.

- 🌐 **[nimrodfisher.com](https://nimrodfisher.com)**: advisory and hands-on AI builds for data teams
- 📚 **[AI Analytics Hub](https://nimrodfisher.com/content)**: free articles, playbooks, MCP and platform directories, weekly updates
- 🤝 Want this tuned to your team's data and workflows? **[Discuss a project](https://nimrodfisher.com/contact)**

## 📐 Also by the maintainer

**[Caliboard](https://caliboard.pro/)**: visual plan review for Claude Code and Codex. See what your agent plans before it writes code: review exact steps, challenge decisions, and approve the revision that becomes code.

---

<div align="center">

**v2.0.0** · MIT · Made by [Nimrod Fisher](https://nimrodfisher.com) · ⭐ Star the repo if it saved you a bad number

</div>
