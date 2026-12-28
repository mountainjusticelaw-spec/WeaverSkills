---
name: sql-pro
description: Optimizes SQL queries, designs database schemas, and troubleshoots performance issues. Use when a user asks why their query is slow, needs help writing complex joins or aggregations, mentions database performance issues, or wants to design or migrate a schema. Invoke for complex queries, window functions, CTEs, indexing strategies, query plan analysis, covering index creation, recursive queries, EXPLAIN/ANALYZE interpretation, before/after query benchmarking, or migrating queries between database dialects (PostgreSQL, MySQL, SQL Server, Oracle).
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: "1.1.0"
  domain: language
  triggers: SQL optimization, query performance, database design, PostgreSQL, MySQL, SQL Server, window functions, CTEs, query tuning, EXPLAIN plan, database indexing
  role: specialist
  scope: implementation
  output-format: code
  related-skills: performance-optimization, architecture-designer, greenfield-migration, deprecation-and-migration
---

# SQL Pro

## Core Workflow

1. **Schema Analysis** - Review database structure, indexes, query patterns, performance bottlenecks
2. **Design** - Create set-based operations using CTEs, window functions, appropriate joins
3. **Optimize** - Analyze execution plans, implement covering indexes, eliminate table scans
4. **Verify** - Run `EXPLAIN ANALYZE` and confirm no large table is sequentially scanned to return only a few rows; if the query does not meet the user's target (sub-100ms is only a default; label it an assumption when the user gives none), iterate on index selection or query rewrite before proceeding
   - _WeaverSkills safeguard:_ `EXPLAIN ANALYZE` executes the statement. Run it only against a development, test, or other non-production database the user has made available, and wrap any `INSERT`, `UPDATE`, or `DELETE` in a transaction that is rolled back. A rollback does not undo everything: sequences still advance, and trigger side effects outside the transaction (external calls, `dblink`) persist. Do not assume database access or credentials; running anything against a production database needs the owner's explicit approval. If no database is available, work from the schema and plans the user supplies and state that performance was not measured.
5. **Document** - Provide query explanations, index rationale, performance metrics

## Boundary (WeaverSkills)

This skill reads, writes and explains SQL; people decide what runs against real databases.

- **May do without asking:** read the schema, queries, plans and statistics the user supplies; write queries, indexes and migration scripts; run anything against a development or test database the user has made available for this work, built from synthetic or approved data.
- **Defaults to a preview:** plain `EXPLAIN` (which does not execute the statement) or the script with its expected effect and its undo, rather than running it.
- **Asks the owner first, naming the statement, its effect and how to reverse it:** any statement against a production or shared database, including `EXPLAIN ANALYZE` (it executes the statement), `CREATE INDEX` (without `CONCURRENTLY` it blocks writes to the table while it builds), `ALTER`, `DROP`, `TRUNCATE`, statistics resets and any DML.
- **Sends and spends nothing:** no queries to outside services, no paid or metered resources; credentials are never asked for in chat and belong in a secret store.
- **Never assumes access:** with no database available, say that performance was not measured.

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Query Patterns | `references/query-patterns.md` | JOINs, CTEs, subqueries, recursive queries |
| Window Functions | `references/window-functions.md` | ROW_NUMBER, RANK, LAG/LEAD, analytics |
| Optimization | `references/optimization.md` | EXPLAIN plans, indexes, statistics, tuning |
| Database Design | `references/database-design.md` | Normalization, keys, constraints, schemas |
| Dialect Differences | `references/dialect-differences.md` | PostgreSQL vs MySQL vs SQL Server specifics |

## Quick-Reference Examples

### CTE Pattern
```sql
-- Isolate expensive subquery logic for reuse and readability
WITH ranked_orders AS (
    SELECT
        customer_id,
        order_id,
        total_amount,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
    WHERE status = 'completed'          -- filter early, before the join
)
SELECT customer_id, order_id, total_amount
FROM ranked_orders
WHERE rn = 1;                           -- latest completed order per customer
```

### Window Function Pattern
```sql
-- Running total and rank within partition — no self-join required
-- ROWS frame plus a unique tie-breaker: with the default RANGE frame, employees
-- hired on the same date all get the same total, which includes each other
SELECT
    department_id,
    employee_id,
    salary,
    SUM(salary)  OVER (PARTITION BY department_id ORDER BY hire_date, employee_id
                       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_payroll,
    RANK()       OVER (PARTITION BY department_id ORDER BY salary DESC) AS salary_rank
FROM employees;
```

### EXPLAIN ANALYZE Interpretation
```sql
-- PostgreSQL: always use ANALYZE to see actual row counts vs. estimates
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT *
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE o.created_at > NOW() - INTERVAL '30 days';
```
Key things to check in the output:
- **Seq Scan on a large table that returns few rows** → add or fix an index (a Seq Scan that reads most of the table is usually the right plan; compare estimated and actual rows first)
- **actual rows ≫ estimated rows** → run `ANALYZE <table>` to refresh statistics
- **Buffers: shared hit** vs **read** → high `read` count signals missing cache / index

### Before / After Optimization Example
```sql
-- BEFORE: correlated subquery, one execution per row (slow)
SELECT o.id AS order_id,
       (SELECT SUM(quantity) FROM order_items oi WHERE oi.order_id = o.id) AS item_count
FROM orders o;

-- AFTER: single aggregation join (fast)
-- COALESCE returns 0 where BEFORE returned NULL for an order with no items;
-- drop it if callers rely on NULL, so the rewrite does not change results
SELECT o.id AS order_id, COALESCE(agg.item_count, 0) AS item_count
FROM orders o
LEFT JOIN (
    SELECT order_id, SUM(quantity) AS item_count
    FROM order_items
    GROUP BY order_id
) agg ON agg.order_id = o.id;

-- Supporting covering index (includes all columns touched by the query)
CREATE INDEX idx_order_items_order_qty
    ON order_items (order_id)
    INCLUDE (quantity);
```

## Constraints

### MUST DO
- Analyze execution plans before recommending optimizations
- Use set-based operations over row-by-row processing
- Apply filtering early in query execution (before joins where possible)
- Use EXISTS over COUNT for existence checks
- Handle NULLs explicitly in comparisons and aggregations
- Create covering indexes for frequent queries
- Test with production-scale data volumes, using synthetic or approved test data rather than a copy of production data

### MUST NOT DO
- Use SELECT * in production queries
- Use cursors when set-based operations work
- Ignore platform-specific optimizations when targeting a specific dialect
- Implement solutions without considering data volume and cardinality

## Output Templates

When implementing SQL solutions, provide:
1. Optimized query with inline comments
2. Required indexes with rationale
3. Execution plan analysis
4. Performance metrics (before/after)
5. Platform-specific notes if applicable

Maintained by [@jeffallan](https://github.com/jeffallan), Principal Consultant at [Synergetic Solutions](https://synergetic.solutions)

[Documentation](https://jeffallan.github.io/claude-skills/skills/language/sql-pro/)
