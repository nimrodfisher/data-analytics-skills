# "Runs But Wrong": SQL Traps Checklist

The dangerous SQL bugs don't error. They return a plausible number that is wrong. This is the most common failure of AI-written SQL, and of human SQL under deadline. Work through this list for any query whose number will be shared.

## Contents
1. Grain and fan-out
2. Joins that change the population
3. Filters and time
4. Aggregation math
5. Definitions and hidden rows
6. Tie-out queries (copy-paste)

---

## 1. Grain and fan-out
- **State the grain out loud**: "one row per order", "one row per user per day". Write it as a comment at the top of the query.
- **Every join must be N:1 or 1:1 toward the grain table.** A 1:N join (orders → order_items) multiplies order-level columns. `SUM(orders.revenue)` after joining items overstates revenue by the average items per order.
- **Two 1:N joins from the same table** (users → orders and users → tickets) create a cross product per user.
- **Fix:** pre-aggregate each 1:N side to the target grain in a CTE, then join.

## 2. Joins that change the population
- `LEFT JOIN b ... WHERE b.col = x` silently becomes an INNER JOIN. Put the condition in `ON`.
- `INNER JOIN` to a dimension drops rows with missing or late dimension keys (new products, unknown users).
- Join on the right key type: `'123'` vs `123`, and trailing spaces or case in string keys.
- Slowly changing dimensions: join on the version valid *at event time*, not the current one.

## 3. Filters and time
- **Wrong date column**: `created_at` vs `completed_at` vs `updated_at` vs `event_date`. Confirm which one the metric definition uses.
- **Time zone**: UTC timestamps vs local-time reporting days. Late-night orders shift days.
- **BETWEEN on timestamps** drops the end date after 00:00:00. Use `>= start AND < end + 1 day`.
- **Partial periods**: the current day, week, or month is incomplete. Never compare it to a full prior period.
- **Late-arriving data**: recent days may still be filling in.

## 4. Aggregation math
- **Average of ratios ≠ ratio of sums.** `AVG(clicks/impressions)` weights a 1-impression row like a 1M-impression row.
- **Integer division** (Postgres, Redshift, SQL Server, DuckDB): `COUNT(a)/COUNT(b)` returns 0 or 1.
- **NULLs**: `COUNT(col)` skips NULLs; `AVG` ignores them (not zero); `SUM` of all NULLs is NULL, not 0.
- **NOT IN with NULLs** returns nothing. Use `NOT EXISTS`.
- **COUNT(*) vs COUNT(DISTINCT id)** after joins: they should match at the grain. If not, you have fan-out.
- **Medians and percentiles** can't be summed or averaged across groups.

## 5. Definitions and hidden rows
- Test, internal, and employee accounts, bots, sandbox orders
- Soft-deleted rows (`deleted_at IS NOT NULL`, `is_active = false`)
- Refunds, cancellations, chargebacks: gross vs. net
- Currency and units: cents vs. dollars, mixed currencies summed together
- Duplicated events from retries (dedupe on event_id)
- **Use the agreed metric definition** (semantic layer / dbt metric) instead of re-deriving it ad hoc

## 6. Tie-out queries (copy-paste)

```sql
-- Grain check: should return 0 rows
SELECT order_id, COUNT(*) FROM <result_or_cte> GROUP BY 1 HAVING COUNT(*) > 1;

-- Fan-out check: compare before and after each join
SELECT COUNT(*) AS rows, COUNT(DISTINCT order_id) AS orders FROM <cte_after_join>;

-- Population check: rows lost by an inner join
SELECT COUNT(*) FROM fact f LEFT JOIN dim d ON f.key = d.key WHERE d.key IS NULL;

-- Total check: the headline number against an independent source
SELECT SUM(amount) FROM finance.revenue_daily WHERE day >= '...' AND day < '...';
```

**Rule:** before sharing, reconcile at least one headline number against a trusted source (finance report, dashboard of record, prior published figure). Explain any gap above 1–2%.
