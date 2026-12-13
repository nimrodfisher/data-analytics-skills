"""
SQL lint for analytics queries: catches the bugs that RUN but return WRONG numbers.

Dependency-free (stdlib only), heuristic and regex-based. It flags risks to
verify; it does not prove a query is correct. Pair it with the checks in
references/ai_sql_traps.md.

Usage:
    python sql_lint.py                                   # demo
    python sql_lint.py --input query.sql --dialect postgres
    python sql_lint.py --sql "SELECT * FROM users" --json

Exit code: 1 if any ERROR, else 0.
Severity: ERROR (fix before running), WARN (likely wrong or costly), INFO (verify).
"""

import argparse
import json
import re
import sys

DESTRUCTIVE = r"\b(DROP|TRUNCATE|DELETE|UPDATE|ALTER|MERGE|INSERT|GRANT|REVOKE)\b"
INT_DIVISION_DIALECTS = {"postgres", "redshift", "sqlserver", "duckdb"}


def _strip(sql: str) -> tuple[str, str]:
    """Return (sql without comments, sql without comments AND string literals)."""
    no_comments = re.sub(r"--[^\n]*", " ", sql)
    no_comments = re.sub(r"/\*.*?\*/", " ", no_comments, flags=re.S)
    no_strings = re.sub(r"'(?:[^']|'')*'", "''", no_comments)
    return no_comments, no_strings


def _where_clauses(q: str) -> list[str]:
    stop = r"\bGROUP\s+BY\b|\bORDER\s+BY\b|\bHAVING\b|\bLIMIT\b|\bQUALIFY\b|\bUNION\b|\bWINDOW\b|\)|;"
    out = []
    for m in re.finditer(r"\bWHERE\b", q, re.I):
        rest = q[m.end():]
        end = re.search(stop, rest, re.I)
        out.append(rest[: end.start()] if end else rest)
    return out


def lint_sql(sql: str, dialect: str = "ansi") -> list[dict]:
    raw, q = _strip(sql)
    Q = q.upper()
    issues: list[dict] = []

    def add(sev, cat, rule, msg):
        issues.append({"severity": sev, "category": cat, "rule": rule, "message": msg})

    # --- Safety -------------------------------------------------------------
    for m in sorted(set(x.upper() for x in re.findall(DESTRUCTIVE, q, re.I))):
        add("ERROR", "safety", "destructive-statement",
            f"{m} statement in an analytics query: run read-only unless this is intentional")
    if re.search(r"\b(DELETE\s+FROM|UPDATE)\b(?:(?!\bWHERE\b).)*?(;|$)", q, re.I | re.S):
        add("ERROR", "safety", "write-without-where", "DELETE/UPDATE without WHERE affects every row")

    # --- Correctness: wrong-but-plausible numbers ----------------------------
    if re.search(r"(!=|<>|=)\s*NULL\b", q, re.I):
        add("ERROR", "correctness", "null-equality", "Comparison with NULL using =/<>/!= is never true: use IS [NOT] NULL")

    if re.search(r"\bNOT\s+IN\s*\(\s*SELECT\b", q, re.I):
        add("WARN", "correctness", "not-in-subquery",
            "NOT IN (SELECT ...) returns no rows if the subquery yields any NULL: use NOT EXISTS")

    joins = re.findall(r"\bJOIN\b", Q)
    has_agg = re.search(r"\b(SUM|COUNT|AVG)\s*\(", Q)
    if has_agg and len(joins) >= 2:
        add("WARN", "correctness", "join-fanout",
            f"Aggregation over {len(joins)} joins: if any join key is not unique on one side, totals inflate. "
            "Check COUNT(*) vs COUNT(DISTINCT key) before/after each join, or pre-aggregate")
    elif has_agg and joins:
        add("INFO", "correctness", "join-fanout",
            "Aggregation after a JOIN: confirm the joined table is unique on the join key (1:1 or N:1)")

    # LEFT JOIN target filtered in WHERE -> silently becomes INNER JOIN
    left_aliases = set()
    for m in re.finditer(r"\bLEFT\s+(?:OUTER\s+)?JOIN\s+([\w.\"`\[\]]+)(?:\s+(?:AS\s+)?(\w+))?", q, re.I):
        table = m.group(1).split(".")[-1].strip("\"`[]")
        alias = m.group(2)
        if alias and alias.upper() not in {"ON", "USING", "WHERE", "LEFT", "INNER", "JOIN"}:
            left_aliases.add(alias)
        left_aliases.add(table)
    for w in _where_clauses(q):
        for a in left_aliases:
            for cm in re.finditer(rf"\b{re.escape(a)}\.\w+\b(?!\s+IS\s+NULL)", w, re.I):
                add("WARN", "correctness", "left-join-filtered",
                    f"WHERE filters on '{cm.group(0)}' from a LEFT JOIN: rows with no match are dropped "
                    "(acts as INNER JOIN). Move the condition into the ON clause if unmatched rows should stay")
                break

    if re.search(r"\bBETWEEN\s+''\s+AND\s+''", q, re.I) and re.search(r"\d{4}-\d{2}-\d{2}", raw):
        add("WARN", "correctness", "between-dates",
            "BETWEEN with date literals on a timestamp column excludes most of the end date: "
            "prefer >= start AND < day_after_end")

    if re.search(r"\bAVG\s*\([^()]*(?:\([^()]*\)[^()]*)*/", Q):
        add("WARN", "correctness", "avg-of-ratios",
            "AVG of a ratio weights every row equally: usually you want SUM(numerator) / SUM(denominator)")

    if dialect in INT_DIVISION_DIALECTS and re.search(r"COUNT\s*\([^)]*\)\s*/\s*(COUNT|SUM)\s*\(", Q):
        add("WARN", "correctness", "integer-division",
            f"COUNT()/COUNT() is integer division in {dialect} (0.37 becomes 0): cast one side to numeric")

    if "/" in re.sub(r"/\*|\*/", "", Q) and "NULLIF" not in Q and re.search(r"\)\s*/\s*\w", Q):
        add("INFO", "correctness", "divide-by-zero", "Division without NULLIF(denominator, 0): may error or return NULL/inf")

    if re.search(r"\bUNION\b(?!\s+ALL)", Q):
        add("INFO", "correctness", "union-dedupe", "UNION removes duplicate rows silently: use UNION ALL unless dedup is intended")

    if re.search(r"\bSELECT\s+DISTINCT\b", Q) and joins:
        add("INFO", "correctness", "distinct-crutch", "DISTINCT with JOINs often hides fan-out: fix the join grain instead")

    dates = sorted(set(re.findall(r"'(\d{4}-\d{2}-\d{2})", raw)))
    if dates:
        add("INFO", "correctness", "hardcoded-dates",
            f"Hardcoded dates {', '.join(dates[:4])}: confirm the time zone and that the period is complete")

    if re.search(r"\b(CURRENT_DATE|CURRENT_TIMESTAMP|NOW\s*\(|GETDATE\s*\(|SYSDATE)\b", Q):
        add("INFO", "correctness", "relative-dates",
            "Relative date function: results change by run time and session time zone; partial current period?")

    # --- Performance / cost ---------------------------------------------------
    if re.search(r"\bSELECT\s+(\w+\.)?\*", Q) and not re.search(r"\bSELECT\s+\*\s+(EXCEPT|EXCLUDE)\b", Q):
        add("WARN", "performance", "select-star", "SELECT *: scans every column (costly on columnar warehouses) and breaks on schema change")

    if re.search(r"\bSELECT\b", Q) and not re.search(r"\b(WHERE|LIMIT|TOP|QUALIFY)\b", Q):
        add("WARN", "performance", "no-filter", "No WHERE or LIMIT: full table scan; add a date/partition filter")

    for w in _where_clauses(q):
        fm = re.search(r"\b(DATE|CAST|LOWER|UPPER|TRIM|DATE_TRUNC|TO_CHAR|EXTRACT|YEAR|MONTH)\s*\(\s*\w+\.?\w*", w, re.I)
        if fm:
            add("INFO", "performance", "function-on-column",
                f"Function on a filtered column ({fm.group(0)}...) can prevent partition pruning/index use: filter the raw column with a range")
            break

    if re.search(r"\bCROSS\s+JOIN\b", Q) or re.search(r"\bFROM\s+[\w.]+(\s+\w+)?\s*,\s*[\w.]+", Q):
        add("WARN", "performance", "cross-join", "CROSS JOIN or comma join: confirm a join condition exists, or rows multiply")

    if re.search(r"\(\s*SELECT\b[^()]*\bORDER\s+BY\b[^()]*\)", Q) and "LIMIT" not in Q and "TOP" not in Q:
        add("INFO", "performance", "order-in-subquery", "ORDER BY inside a subquery/CTE has no effect on the final result")

    if not issues:
        add("OK", "-", "clean", "No issues found by heuristics: still tie out one number against a known source")
    order = {"ERROR": 0, "WARN": 1, "INFO": 2, "OK": 3}
    return sorted(issues, key=lambda i: order[i["severity"]])


def main() -> None:
    p = argparse.ArgumentParser(description="Lint an analytics SQL query for correctness, safety, and cost risks.")
    p.add_argument("--input", help="Path to .sql file")
    p.add_argument("--sql", help="SQL string inline")
    p.add_argument("--dialect", default="ansi",
                   choices=["ansi", "snowflake", "bigquery", "postgres", "redshift", "databricks", "duckdb", "mysql", "sqlserver"])
    p.add_argument("--json", action="store_true", help="Output JSON")
    args = p.parse_args()

    if args.input:
        sql = open(args.input, encoding="utf-8").read()
    elif args.sql:
        sql = args.sql
    else:
        sql = """
        SELECT c.region, COUNT(o.id) / COUNT(DISTINCT c.id) AS orders_per_customer,
               SUM(oi.amount) AS revenue
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id
        JOIN order_items oi ON oi.order_id = o.id
        WHERE o.status = 'completed'
          AND o.created_at BETWEEN '2026-11-01' AND '2026-11-30'
        GROUP BY 1
        """
        print("DEMO query:" + sql)
        args.dialect = "postgres"

    issues = lint_sql(sql, args.dialect)
    if args.json:
        print(json.dumps(issues, indent=2))
    else:
        for i in issues:
            print(f"[{i['severity']:<5}] {i['category']:<11} {i['rule']:<22} {i['message']}")
    sys.exit(1 if any(i["severity"] == "ERROR" for i in issues) else 0)


if __name__ == "__main__":
    main()
