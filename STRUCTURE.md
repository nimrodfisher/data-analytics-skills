# Repository Structure

## Root Files

```
data-analytics-skills/
├── README.md                    # Landing page
├── QUICKSTART.md                # 5-minute getting started guide
├── STRUCTURE.md                 # This file
├── CLAUDE.md                    # Contributor guidance for Claude Code
├── skill-map.svg                # Skill map (rendered in README)
├── assets/banner.svg            # README banner
├── validate_skills.py           # Skill structure validation
├── 01-… 06-…/                   # The 26 skills, by category
│
│   Claude Code plugin (data-analytics)
├── .claude-plugin/
│   ├── plugin.json              # Manifest; "skills" lists the six category folders
│   └── marketplace.json         # Lets users run /plugin marketplace add nimrodfisher/data-analytics-skills
├── commands/                    # 8 workflow commands (/data-analytics:why-did-it-move, ...)
├── agents/analysis-reviewer.md  # Independent reviewer subagent
├── output-styles/analyst.md     # Answer-first analyst output style
└── hooks/
    ├── hooks.json               # PreToolUse SQL guardrail + SessionStart context check
    ├── sql_guard.py             # Reuses sql-review/scripts/sql_lint.py; always fail-open
    └── session_context.py       # Reports whether DATA_CONTEXT.md exists
```

## Skill Structure Pattern

Every skill lives inside its category folder. Most skills follow this full layout:

```
<category>/<skill-name>/
├── SKILL.md                # Skill definition, workflow, inputs, outputs (required)
├── scripts/                # Reusable Python / SQL scripts
├── references/             # Detailed guides and reference documentation
└── assets/                 # Output templates (Markdown, HTML, YAML)
```

`SKILL.md` is the only required file. `scripts/`, `references/`, and `assets/` are present in most skills and can be extended with company-specific content.

## Categories and Skills

### 01-data-quality-validation/ — 3 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| programmatic-eda | ✓ | ✓ | ✓ |
| data-quality-audit | ✓ | ✓ | ✓ |
| sql-review | ✓ | ✓ | ✓ |

### 02-documentation-knowledge/ — 4 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| semantic-model-builder | ✓ | ✓ | ✓ |
| analysis-documentation | ✓ | ✓ | ✓ |
| data-dictionary | ✓ | ✓ | ✓ |
| metric-reconciliation | ✓ | ✓ | ✓ |

### 03-data-analysis-investigation/ — 8 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| cohort-analysis | ✓ | ✓ | ✓ |
| segmentation-analysis | ✓ | ✓ | ✓ |
| funnel-analysis | ✓ | ✓ | ✓ |
| time-series-analysis | ✓ | ✓ | ✓ |
| metric-movement-explainer | ✓ | ✓ | ✓ |
| experiment-design | ✓ | ✓ | ✓ |
| ab-test-analysis | ✓ | ✓ | ✓ |
| business-metrics-calculator | ✓ | ✓ | ✓ |

### 04-data-storytelling-visualization/ — 5 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| data-storytelling | — | ✓ | ✓ |
| visualization-builder | ✓ | ✓ | ✓ |
| executive-summary | ✓ | ✓ | ✓ |
| recurring-report | ✓ | ✓ | ✓ |
| dashboard-specification | — | ✓ | ✓ |

### 05-stakeholder-communication/ — 4 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| request-triage | — | ✓ | ✓ |
| analysis-qa | ✓ | ✓ | ✓ |
| explain-methodology | ✓ | ✓ | ✓ |
| impact-quantification | ✓ | ✓ | ✓ |

### 06-workflow-optimization/ — 2 skills
| Skill | scripts | references | assets |
|-------|:-------:|:----------:|:------:|
| analysis-planning | — | ✓ | ✓ |
| data-context-setup | ✓ | ✓ | ✓ |

## Summary Statistics

| | Count |
|-|------:|
| Total skills | 26 |
| Categories | 6 |
| Skills with scripts | 22 |
| Skills with references | 26 |
| Skills with assets | 26 |

## Adding Company-Specific Content

The fastest route is a project-level `DATA_CONTEXT.md` (run `/data-analytics:setup-data-context`), which every skill reads. For skill-specific context, you can also drop files into any skill's `references/` folder to give Claude persistent context without modifying the core `SKILL.md`:

```
skill-name/
├── SKILL.md
└── references/
    ├── company-schema.md       ← table/column definitions
    ├── metric-definitions.md   ← standard formulas
    └── business-rules.md       ← thresholds, edge cases
```

Claude will pull these automatically when the skill runs.
