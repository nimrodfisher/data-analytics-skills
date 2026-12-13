---
name: visualization-builder
description: Choose the right chart and make it say one thing clearly, with a takeaway title, visual hierarchy, annotations, and accessible colors. Use when picking a chart type, fixing a cluttered or misleading chart, building charts for a deck or report, or making visuals that work without verbal explanation.
---

# Visualization Builder

Every chart should make one point that a reader gets in 5 seconds. The title states the point; the design makes it obvious.

## When to use
- Choosing a chart type for a specific message
- A chart is cluttered, misleading, or doesn't land
- Executive charts that must work without a presenter
- Consistent, accessible styling across a report or dashboard

## Process
1. **Write the message first**: one sentence ("Mobile churn is 2× desktop"). No message, no chart.
2. **Pick the form from the message type**: comparison → bar; trend → line; part-to-whole → stacked bar (pie only for 2–3 parts); distribution → histogram/box; relationship → scatter. `scripts/chart_builder.py --recommend --data-type comparison --categories 6` suggests a type. See `references/chart_selection_guide.md`.
3. **Aggregate before plotting**: data at the chart's grain. Never let the chart library aggregate silently.
4. **Build the base**: `scripts/chart_builder.py --plot bar --labels "A,B,C" --values "10,20,15" --title "..."` (matplotlib with clean defaults), or `--spec-only` for a JSON spec to hand to a BI tool. Set axes deliberately: bars start at zero; lines may not.
5. **Apply hierarchy**: highlight the series that carries the message and grey out the rest. Remove chart junk (heavy gridlines, borders, legends that could be direct labels). See `references/visual_design_principles.md`.
6. **Annotate**: takeaway title, direct labels, reference lines (target, prior period), and events. Add source and data date.
7. **Check**: readable at display size, works in greyscale and for color-blind readers, message clear in 5 seconds. Document in `assets/viz_spec_template.md` if it's part of a larger deliverable.

## Inputs the skill needs
- Required: the data (at the right grain) and the single message
- Required: audience and medium (slide, report, dashboard, email)
- Optional: brand colors, accessibility requirements

## Output
- Chart (PNG) or JSON chart spec
- Viz spec: message, data source, chart type, annotations, export settings

## Common traps
- Titles that name variables ("Churn by device") instead of stating the finding
- Truncated bar axes exaggerating differences
- Rainbow palettes and more than ~6 colors
- Dual y-axes implying correlation
- Pie charts with many slices
