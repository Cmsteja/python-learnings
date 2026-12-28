---
topic: SQL basics
category: database
status: todo
tags: [sql, database]
---

# SQL basics

> Shared concepts for all relational databases.

## What it is

## Why it matters

## Key concepts
- SELECT / WHERE / ORDER BY
- JOINs
- GROUP BY / aggregates
- Indexes
- Transactions and isolation levels

---

title: SQL & Database Internals Reference Guide source: "\[\[Give Me 35 Minutes, I'll Give You 15 Years of SQL Knowledge\]\] - Ankit Bansal" url: https://www.youtube.com/watch?v=fEztCWkXrAg tags:

* sql
* database
* performance-tuning
* backend
* engineering created: 2026-12-27

---

# SQL & Database Internals Reference Guide

> \[!info\] Context Quick-reference notes based on **[Give Me 35 Minutes, I'll Give You 15 Years of SQL Knowledge](https://www.youtube.com/watch?v=fEztCWkXrAg)** by Ankit Bansal. The video traces an e-commerce database (*Namaste Mart*) scaling from 100 orders to 2.5 crore (25M+) orders.

---

## 1. Query Execution & Storage Basics

### Lesson 1: What Happens When You Press Execute

1. **Grammar Check:** Parses SQL text for syntax errors (e.g., missing brackets/commas).
2. **Name Check:** Verifies that referenced tables, views, and columns exist in the schema.
3. **The Optimizer:** SQL specifies *what* you want, not *how* to get it. Like Google Maps, the optimizer evaluates routes, estimates costs, and picks the cheapest **execution plan**.
4. **Execution & Plan Caching:** Runs the plan and caches it in memory for reuse.
   * *Catch:* Stale data/statistics can cause the optimizer to reuse a bad route.

### Lesson 2: Data Lives in Pages, Not Rows

* Databases read/write in fixed units called **8 KB pages**, not individual rows.
* Reading 1 row vs. 100 small rows costs **1 logical read** if they fit on the same page.
* Wide columns reduce row density (e.g., 100 wide rows = 34 logical reads).
* > \[!tip\] Rule of Thumb Don't count rows—**count pages**.

### Lesson 3: Why the Second Run Is Faster (Buffer Pool)

* **First Run (Cold Cache):** Reads pages from **disk** (slow) and caches them in memory (**buffer pool**).
* **Second Run (Warm Cache):** Reads directly from memory (0 disk reads).
* Memory is finite; older/unused pages eventually get evicted.
* > \[!tip\] Rule of Thumb Compare **logical reads**, not just execution time, when benchmarking queries.

---

## 2. Indexes & Query Optimization

### Lesson 4: Table Scan vs. Index

* **Table Scan:** Reading every page (\~16,000 pages for 1M rows) to find a few rows.
* **B-tree Index:** Tree structure (Root → Intermediate → Leaf pages). Drops 1M-row lookup from \~16,000 pages to **\~10 pages**. Even at 25M+ rows, tree depth stays at **3 levels**.
* **Trade-off:** Consumes disk space and slows down `INSERT`/`UPDATE`/`DELETE`. Index only columns you filter or join on.

### Lesson 5: Clustered vs. Non-Clustered Indexes

* **Clustered Index:** Physically sorts the actual table rows (like a dictionary). **Only 1 per table** (default on Primary Key in SQL Server).
* **Non-Clustered Index:** Separate sorted structure with pointers back to the main table (like a book index). **Multiple allowed**.
* **Key Lookup:** Extra trips to the main table when an index doesn't contain all requested columns.
* **Covering Index:** Includes all queried columns (`INCLUDE (...)`), dropping reads to **3 pages with 0 lookups**.
  * Avoid `SELECT *`—it breaks covering indexes.

### Lesson 6: Why Your Index Is Ignored (SARGability)

1. **Functions on columns:** `YEAR(order_date)` forces a full scan (2,120 pages). Use clean date ranges (`>=` and `<`) instead (94 pages).
2. **Data type mismatch:** Comparing a string column to a number triggers implicit conversion (\~3,000 pages). Match types with quotes (3 pages).
3. **Leading wildcards:** `LIKE '%...'` breaks B-tree sorting.
4. **Valid Scan Exception:** When matching a large portion of the table (e.g., 400k rows in Mumbai), a full table scan (\~16k pages) is cheaper than 400k random key lookups (>1.2M pages).

### Lesson 7: Statistics (When the Optimizer Guesses Wrong)

* **Statistics** are lightweight metadata histograms the optimizer uses to estimate row counts.
* Stale stats cause bad plans (e.g., a 30k-row surge stayed under the \~31k auto-update threshold; optimizer guessed \~1k rows and picked an index + lookups: \~92k pages vs. \~17k for a scan).
* Fix with `UPDATE STATISTICS`.
* > \[!tip\] Rule of Thumb If a fast query suddenly slows down, compare **Estimated Rows vs. Actual Rows** in the execution plan.

---

## 3. Joins & Data Integrity

### Lesson 8: How Databases Join Two Tables

| Algorithm | Best For | Behavior / Notes |
| :--- | :--- | :--- |
| **Nested Loop** | Few rows | Loops outer rows, looks up inner index. Terrible for large sets. |
| **Hash Join** | Large unsorted sets | Builds hash buckets from smaller table in memory; probes with larger table. Slow if it spills to disk. |
| **Merge Join** | Pre-sorted inputs | Walks both lists simultaneously with two pointers. |

### Lesson 9: The Join That Doubled Revenue (Fan-Out)

* Joining a 1-to-many relationship (`orders` → `payments` with split payments) silently duplicated rows and doubled reported revenue (5 crore → 10 crore).
* > \[!warning\] Don't use `DISTINCT` `DISTINCT` merges legitimately equal amounts from *different* orders.
* **Fix:** Pre-aggregate the child table to **1 row per join key** before joining.
* Always compare row counts before and after joins.

---

## 4. Transactions, Durability & Concurrency

### Lesson 10: Atomicity (All or Nothing)

* Wrap multi-step changes in `BEGIN TRANSACTION ... COMMIT` so they succeed or fail together (**Atomicity**).
* In SQL Server, use `SET XACT_ABORT ON` so any runtime error automatically rolls back the entire transaction instead of falling through to `COMMIT`.

### Lesson 11: Durability & The Transaction Log

* Modified pages live in memory first. Changes are written to the **transaction log** on disk *before* returning success (**Write-Ahead Logging / Durability**).
* Data pages flush to the main file later during **checkpoints**.
* **Crash recovery:** Redoes committed log entries, rolls back uncommitted ones.
* **Batching:** Wrapping 10k inserts in one transaction cuts execution from >2s (10k log writes) to <0.1s (\~20 writes).
* Never delete an active log file in Full Recovery mode—take **log backups** to clear it.

### Lesson 12: Locking & Concurrency

* **Race condition:** Two concurrent reads seeing `stock = 1` both update, causing `stock = -1`.
* **Fix:** Combine check and update into **one atomic statement**:

  ```sql
  UPDATE inventory
  SET stock = stock - 1
  WHERE item_id = 10 AND stock > 0;
  ```
* Keep transactions short (no external API/payment calls inside transactions).
* Avoid `NOLOCK` (dirty reads). Use **Read Committed Snapshot Isolation (RCSI)** so readers see the last committed version without blocking writers.

### Lesson 13: Deadlocks

* Cyclic waiting: Session A holds X waiting for Y; Session B holds Y waiting for X.
* Engine kills one as the **deadlock victim** and rolls it back.
* **Prevention:**
  * Always lock resources in the **same order**.
  * Keep transactions short and well-indexed.
  * Implement retry logic for deadlock errors.
  * Inspect history via SQL Server's `system_health` extended events.

---

## 5. Scaling for Massive Tables & Analytics

### Lesson 14: Columnstore Indexes (OLAP vs. OLTP)

* **Rowstore:** Stores entire rows together. Best for transactional single-row lookups (OLTP).
* **Columnstore:** Stores each column separately with heavy compression (3 GB → 1 GB). Greatly speeds up aggregations (800 ms → 13 ms).
* *Trade-off:* Reassembling full rows in columnstore is expensive (\~5,000 pages vs. 4 in rowstore).

### Lesson 15: Partitioning

* Splits a single logical table into physical chunks (e.g., monthly partitions).
* Dropping/truncating 700k old rows shifts from \~5s + 160 MB log to **milliseconds + 13 log records**.
* Clean date filters trigger **partition elimination** (reads \~11k pages instead of 400k).
* Don't partition small tables—queries without the partition key must scan every partition.

---

## 6. Quick Debugging Checklist

When a query is slow, ask these **5 questions**:

1. **Is it waiting?** → Check for locks, blocking, or deadlocks (`system_health`).
2. **How many pages did it read?** → Check logical reads, missing/non-covering indexes, functions on columns, or data type mismatches.
3. **Is the row estimate way off?** → Compare Estimated vs. Actual Rows; run `UPDATE STATISTICS`.
4. **Are there more rows than expected?** → Check joins for 1-to-many fan-out; pre-aggregate child tables first.
5. **Is it a huge report or massive table?** → Consider **columnstore indexes** (analytics) and **partitioning** (time-series/archival).