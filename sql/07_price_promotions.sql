-- 07 Price and promotion effect: when a product sells below its usual (most common)
-- price, do customers buy more units per line? A discount proxy, since the data has no promo flag.
WITH base AS (
  SELECT stock_code, unit_price, COUNT(*) AS n,
         ROW_NUMBER() OVER (PARTITION BY stock_code ORDER BY COUNT(*) DESC, unit_price DESC) AS r
  FROM sales GROUP BY stock_code, unit_price
), list_price AS (
  SELECT stock_code, unit_price AS usual_price FROM base WHERE r = 1
), lines AS (
  SELECT s.*, l.usual_price,
         CASE WHEN s.unit_price < l.usual_price * 0.95 THEN 'discounted (5%+ below usual)'
              WHEN s.unit_price > l.usual_price * 1.05 THEN 'above usual'
              ELSE 'at usual price' END AS price_band
  FROM sales s JOIN list_price l USING (stock_code)
)
SELECT price_band, COUNT(*) AS lines,
       ROUND(AVG(quantity), 1) AS avg_units_per_line,
       ROUND(SUM(revenue), 0) AS revenue,
       ROUND(100.0 * SUM(revenue) / SUM(SUM(revenue)) OVER (), 1) AS revenue_share_pct
FROM lines GROUP BY price_band ORDER BY avg_units_per_line DESC;
