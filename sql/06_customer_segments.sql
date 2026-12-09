-- 06 Wholesale vs. retail-sized buyers, and customer concentration.
-- Segment by average order value per customer (identified customers only).
WITH c AS (
  SELECT customer_id,
         COUNT(DISTINCT invoice)          AS orders,
         SUM(revenue)                     AS revenue,
         SUM(revenue) / COUNT(DISTINCT invoice) AS aov
  FROM sales WHERE customer_id IS NOT NULL GROUP BY customer_id
), s AS (
  SELECT *, CASE WHEN aov >= 1000 THEN '1 Wholesale (AOV >= 1,000)'
                 WHEN aov >= 300  THEN '2 Mid (300-999)'
                 ELSE '3 Small (< 300)' END AS segment
  FROM c
)
SELECT segment, COUNT(*) AS customers,
       ROUND(SUM(revenue),0) AS revenue,
       ROUND(100.0 * SUM(revenue) / SUM(SUM(revenue)) OVER (), 1) AS revenue_share_pct,
       ROUND(AVG(orders),1) AS avg_orders,
       ROUND(100.0 * SUM(orders > 1) / COUNT(*), 1) AS repeat_pct
FROM s GROUP BY segment ORDER BY segment;
