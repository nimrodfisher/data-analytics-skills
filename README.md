<div align="center">

# Data Analytics Skills for Claude & Codex

**26 portable AI-powered skills that turn Claude or Codex into a hands-on analytics partner**

*No setup required · Works for any company or industry*

<br>

[![](https://img.shields.io/badge/26_Skills-4a9eed?style=for-the-badge)](./README.md#-skill-categories)&nbsp;
[![](https://img.shields.io/badge/6_Categories-8b5cf6?style=for-the-badge)](./README.md#-skill-categories)&nbsp;
[![](https://img.shields.io/badge/Zero_Setup-22c55e?style=for-the-badge)](./README.md#-quick-start)&nbsp;
[![](https://img.shields.io/badge/Any_Industry-f59e0b?style=for-the-badge)](./README.md#why-these-skills-are-different)

</div>

---

## What's in this repo?

A structured library of **skills** (reusable instruction sets) that Claude Code or Codex activates on demand to help with every stage of the analyst workflow: from data quality checks and deep-dive analysis, through documentation and dashboards, all the way to stakeholder communication. Skills follow the open Agent Skills standard (a plain `SKILL.md` format), so they also work with other compatible agents like Cursor and Windsurf.

---

## 🗺️ Skill Map

![Data Analytics Skill Map](./skill-map.svg)

> [Open interactive version on Excalidraw](https://excalidraw.com/#json=wWcmLjEVHAYl4I4fynPSm,d8UC4Lexp2iSy5OPfIyJPQ)

---

## Why these skills are different

> [!NOTE]
> Traditional AI assistants require extensive upfront configuration — schemas, metric definitions, business rules — before they're useful. **These skills work on-demand.**

| Traditional approach | These skills |
|---------------------|--------------|
| Needs prep before use | Zero setup required |
| Breaks when business rules change | Adapts naturally |
| Company-specific, hard to share | Portable across any org |
| Silent on assumptions | Teaches you what context matters |

Each skill asks targeted questions to gather exactly what it needs, then executes a complete, structured workflow.

---

## 📚 Skill Categories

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

---
## 📐 Also by the maintainer

**[Caliboard](https://caliboard.pro/)** — visual plan review for Claude Code and Codex. See what your agent plans before it writes code: review exact steps, challenge decisions, and approve the revision that becomes code.

---

<div align="center">

**Version:** 1.2.0 &nbsp;·&nbsp; **Maintainer:** Nimrod Fisher &nbsp;·&nbsp; **Last Updated:** September 2026


## 🚀 Quick Start

### Install

Each skill is a folder containing a `SKILL.md` (plus optional `scripts/`, `references/`, and `assets/`). Clone the repo and copy the skills you want into your agent's skills directory:

```bash
git clone https://github.com/nimrodfisher/data-analytics-skills.git
```

**Claude Code:** personal skills (all projects) go in `~/.claude/skills/`, project skills in `.claude/skills/` inside your project:

```bash
cp -r 01-data-quality-validation/programmatic-eda ~/.claude/skills/
```

**Codex:** user skills (all repos) go in `~/.agents/skills/`, repo skills in `.agents/skills/` at the repository root:

```bash
cp -r 01-data-quality-validation/programmatic-eda ~/.agents/skills/
```

New here? [QUICKSTART.md](./QUICKSTART.md) walks you through your first skill in 5 minutes, and [STRUCTURE.md](./STRUCTURE.md) explains how every skill is packaged.

> [!TIP]
> Describe your task to Claude or Codex naturally — it will select and activate the right skill automatically. No slash commands needed.

**Example:**

```
You:    "I need to understand why our activation rate dropped 12% last week"
Agent:  [activates metric-movement-explainer, asks for metric data and context]
You:    [provides data and business context]
Agent:  [runs structured investigation with hypothesis testing]
```

### Which skill to start with?

| You need to... | Start here |
|---------------|-----------|
| Explore an unfamiliar dataset | `programmatic-eda` → `data-quality-audit` |
| Write or review SQL | `sql-review` + `data-dictionary` |
| Understand a metric drop/spike | `metric-movement-explainer` |
| Analyze experiment results | `ab-test-analysis` |
| Build a dashboard | `dashboard-specification` + `visualization-builder` |
| Present to leadership | `data-storytelling` + `executive-summary` |
| Document your methodology | `analysis-documentation` + `explain-methodology` |
| Start a complex analysis | `analysis-planning` first, always |

---

## 📖 How skills work

Each skill follows the same **on-demand context pattern**:

1. **Request minimum viable context** — your agent asks only what's essential to start
2. **Execute the workflow** — structured, step-by-step analytical process
3. **Surface assumptions** — anything uncertain is flagged, not silently assumed
4. **Deliver a consistent output** — templated result you can share or iterate on

> [!NOTE]
> Skills degrade gracefully: if you can't provide everything, your agent states what it's assuming and proceeds.

---

## 🛠️ Customization

Skills work out-of-the-box. To make them company-specific, add a `references/` folder inside any skill with:

```
skill-name/
├── SKILL.md
└── references/
    ├── company-schema.md       ← your table/column definitions
    ├── metric-definitions.md   ← standard metric formulas
    └── business-rules.md       ← thresholds, edge cases, etc.
```

Your agent will pull this context automatically when the skill runs.

---

## 🎓 Suggested ramp-up

**Week 1 — Get comfortable**
- Run `programmatic-eda` on a familiar dataset
- Practice providing context when your agent asks
- Use `analysis-planning` at the start of your next project

**Week 2–3 — Add your core toolkit**
- Set up `semantic-model-builder` for your key metrics (saves time forever)
- Add `sql-review` to your SQL workflow
- Pick 2 analysis skills that match your domain

**Week 4+ — Go advanced**
- Chain 4–5 skills end-to-end on a full project
- Add company-specific references to the skills you use most
- Build team context documents for shared onboarding

</div>
