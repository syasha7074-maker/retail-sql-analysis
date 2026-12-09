-- 05 Product performance and Pareto concentration, on NET revenue (sales minus returns).
-- Net matters: two bulk orders (about 81,000 and 74,000 units) were cancelled the same day
-- and would otherwise put the wrong products at the top.
WITH gross AS (
  SELECT stock_code, MAX(description) AS description, SUM(revenue) AS gross, SUM(quantity) AS units
  FROM sales GROUP BY stock_code
), ret AS (
  SELECT stock_code, SUM(revenue_returned) AS returned FROM returns GROUP BY stock_code
), p AS (
  SELECT g.stock_code, g.description, g.units,
         g.gross - COALESCE(r.returned, 0) AS revenue
  FROM gross g LEFT JOIN ret r USING (stock_code)
  WHERE g.gross - COALESCE(r.returned, 0) > 0
), ranked AS (
  SELECT *, ROW_NUMBER() OVER (ORDER BY revenue DESC)                       AS rnk,
         SUM(revenue) OVER (ORDER BY revenue DESC ROWS UNBOUNDED PRECEDING)
           / SUM(revenue) OVER ()                                          AS cum_share,
         COUNT(*) OVER ()                                                  AS n_products
  FROM p
)
SELECT rnk, stock_code, description, ROUND(revenue,0) AS net_revenue, units,
       ROUND(100.0 * cum_share, 1) AS cum_share_pct, n_products
FROM ranked ORDER BY rnk;
