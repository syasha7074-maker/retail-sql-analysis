-- Returns & cancellations analysis for the BA case study.
-- Runs on retail.db built by ../build_db.py and ../sql/02_clean_views.sql (views: sales, returns).
-- Period: Dec 2009 - Nov 2011 (two full years). Y1 = Dec 2009 - Nov 2010, Y2 = Dec 2010 - Nov 2011.

-- Q1 Headline vs everyday return rate. "Large" = a cancellation invoice worth GBP 1,000 or more.
WITH big AS (
  SELECT invoice FROM returns WHERE month <= '2011-11'
  GROUP BY invoice HAVING SUM(revenue_returned) >= 1000
),
s AS (
  SELECT CASE WHEN month <= '2010-11' THEN 'Y1' ELSE 'Y2' END AS period, SUM(revenue) AS gross_sales
  FROM sales WHERE month <= '2011-11' GROUP BY 1
),
r AS (
  SELECT CASE WHEN month <= '2010-11' THEN 'Y1' ELSE 'Y2' END AS period,
         SUM(revenue_returned) AS returned_all,
         SUM(CASE WHEN invoice NOT IN (SELECT invoice FROM big) THEN revenue_returned ELSE 0 END) AS returned_everyday
  FROM returns WHERE month <= '2011-11' GROUP BY 1
)
SELECT s.period, ROUND(gross_sales) AS gross_sales, ROUND(returned_all) AS returned_all,
       ROUND(100.0 * returned_all / gross_sales, 2) AS headline_rate_pct,
       ROUND(returned_everyday) AS returned_everyday,
       ROUND(100.0 * returned_everyday / gross_sales, 2) AS everyday_rate_pct
FROM s JOIN r USING (period) ORDER BY period;

-- Q2 Cancellation invoices by size band: count vs value.
WITH inv AS (
  SELECT invoice, SUM(revenue_returned) AS v FROM returns WHERE month <= '2011-11' GROUP BY invoice
)
SELECT CASE WHEN v < 100 THEN '1: under 100' WHEN v < 1000 THEN '2: 100-999'
            WHEN v < 10000 THEN '3: 1,000-9,999' ELSE '4: 10,000+' END AS size_band_gbp,
       COUNT(*) AS invoices,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM inv), 1) AS pct_invoices,
       ROUND(SUM(v)) AS value_returned,
       ROUND(100.0 * SUM(v) / (SELECT SUM(v) FROM inv), 1) AS pct_value
FROM inv GROUP BY 1 ORDER BY 1;

-- Q3 Monthly headline vs everyday return rate.
WITH big AS (
  SELECT invoice FROM returns WHERE month <= '2011-11'
  GROUP BY invoice HAVING SUM(revenue_returned) >= 1000
),
s AS (SELECT month, SUM(revenue) AS g FROM sales WHERE month <= '2011-11' GROUP BY month),
r AS (
  SELECT month, SUM(revenue_returned) AS rr,
         SUM(CASE WHEN invoice NOT IN (SELECT invoice FROM big) THEN revenue_returned ELSE 0 END) AS rr_small
  FROM returns WHERE month <= '2011-11' GROUP BY month
)
SELECT month, ROUND(100.0 * rr / g, 2) AS headline_rate_pct, ROUND(100.0 * rr_small / g, 2) AS everyday_rate_pct
FROM s JOIN r USING (month) ORDER BY month;

-- Q4 Products returned most often (by number of cancellation invoices), with their return rate.
WITH r AS (
  SELECT stock_code, MAX(description) AS description, COUNT(DISTINCT invoice) AS return_invoices,
         SUM(revenue_returned) AS rr
  FROM returns WHERE month <= '2011-11' GROUP BY stock_code
),
s AS (SELECT stock_code, SUM(revenue) AS g FROM sales WHERE month <= '2011-11' GROUP BY stock_code)
SELECT r.stock_code, r.description, r.return_invoices, ROUND(r.rr) AS value_returned,
       ROUND(s.g) AS gross_sales, ROUND(100.0 * r.rr / s.g, 2) AS return_rate_pct
FROM r JOIN s USING (stock_code)
ORDER BY r.return_invoices DESC LIMIT 10;

-- Q5 Data gaps that block root-cause analysis.
SELECT COUNT(*) AS cancellation_lines,
       SUM(customer_id IS NULL) AS lines_without_customer,
       COUNT(DISTINCT CASE WHEN customer_id IS NULL THEN invoice END) AS invoices_without_customer,
       0 AS lines_with_reason_code,          -- the source system has no reason-code field
       0 AS lines_linked_to_original_order   -- no field links a cancellation to its original invoice
FROM returns WHERE month <= '2011-11';
