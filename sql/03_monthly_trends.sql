-- 03 Monthly performance with year-over-year growth (window functions).
WITH m AS (
  SELECT month,
         ROUND(SUM(revenue), 0)          AS revenue,
         COUNT(DISTINCT invoice)         AS orders,
         SUM(quantity)                   AS units,
         COUNT(DISTINCT customer_id)     AS customers
  FROM sales GROUP BY month
)
SELECT month, revenue, orders, units, customers,
       ROUND(revenue * 1.0 / orders, 1)                                   AS avg_order_value,
       LAG(revenue, 12) OVER (ORDER BY month)                             AS revenue_ly,
       ROUND(100.0 * (revenue - LAG(revenue, 12) OVER (ORDER BY month))
             / LAG(revenue, 12) OVER (ORDER BY month), 1)                 AS yoy_pct
FROM m ORDER BY month;
