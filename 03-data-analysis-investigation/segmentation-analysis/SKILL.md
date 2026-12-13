---
name: segmentation-analysis
description: Segment customers or users into actionable groups (rule-based, RFM, or clustering), profile each segment against the average, and map segments to strategies. Use when asked "who are our best customers?", to build target groups for marketing, find at-risk users, validate an existing segmentation, or compare a metric across segments.
---

# Segmentation Analysis

A segmentation is only useful if you'd treat each segment differently. Start from the decision, not the algorithm.

## When to use
- Identifying best, at-risk, or dormant customers
- Building target groups for campaigns, pricing, or onboarding
- Prioritizing product work by high-value behavior
- Validating or replacing an arbitrary existing segmentation
- Profiling a metric across existing segments

## Process
1. **Start from the decision**: what will be done differently per segment? That sets the variables and the number of segments (usually 3–7). See `references/segmentation_approaches.md`.
2. **Pick the approach**:
   - **Rule-based**: business thresholds (plan, tenure, spend). Transparent and easy to operationalize.
   - **RFM**: recency, frequency, monetary quintiles. Strong default for transactional businesses.
   - **Clustering (k-means etc.)**: when behavior patterns are unknown. Scale variables, cap outliers, and pick k with elbow and silhouette (> 0.3). Implement in pandas/numpy or your warehouse.
3. **Assign segments**: add a `segment` column to user-level data, check that segments don't overlap, and verify each has at least ~100 users.
4. **Profile**: `scripts/segmentation_runner.py --csv users.csv --segment-col segment --metric-col revenue --agg mean` shows size, share, and metric vs. the overall average per segment. Name each segment by its 2–3 defining traits.
5. **Validate**: are segments distinct, stable over time, and actionable? Would you really treat each one differently?
6. **Map to strategy and report**: Retain & Expand, Monetize, Activate, Win-Back, Sunset. Fill `assets/segment_profile_template.md` with profiles, strategies, and a tracking plan.

## Inputs the skill needs
- Required: user-level data with attributes and behavioral metrics (recency, frequency, revenue, usage)
- Required: the business goal the segments serve
- Optional: existing segmentation to validate, outcome metric to compare segments on

## Output
- Segment assignments and profiles (size, defining traits, metric vs. average)
- Strategy per segment with tracking metrics
- Segment profile document

## Common traps
- Clustering first, then searching for a use case
- Too many segments to operationalize
- Unscaled variables, so revenue dominates the clusters
- Segments built on outcomes you then "discover" they predict (leakage)
