-- 04 Market (country) performance: share of revenue and year-over-year change.
-- Year 1 = Dec 2009 - Nov 2010, Year 2 = Dec 2010 - Nov 2011 (full 12-month windows).
WITH y AS (
  SELECT country,
         SUM(CASE WHEN month BETWEEN '2009-12' AND '2010-11' THEN revenue END) AS rev_y1,
         SUM(CASE WHEN month BETWEEN '2010-12' AND '2011-11' THEN revenue END) AS rev_y2,
         COUNT(DISTINCT customer_id) AS customers
  FROM sales GROUP BY country
)
SELECT country, customers,
       ROUND(rev_y1, 0) AS rev_y1, ROUND(rev_y2, 0) AS rev_y2,
       ROUND(100.0 * rev_y2 / SUM(rev_y2) OVER (), 2)       AS share_y2_pct,
       ROUND(100.0 * (rev_y2 - rev_y1) / rev_y1, 1)          AS yoy_pct
FROM y ORDER BY rev_y2 DESC;
