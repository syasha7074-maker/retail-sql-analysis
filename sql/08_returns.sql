-- 08 Returns (cancellations) as a share of gross sales, by year and for the products returned most.
SELECT CASE WHEN s.month <= '2010-11' THEN 'Y1 Dec09-Nov10' WHEN s.month <= '2011-11' THEN 'Y2 Dec10-Nov11' ELSE 'Dec 2011 (partial)' END AS period,
       ROUND(SUM(s.revenue),0) AS gross_sales,
       ROUND(r.returned,0) AS returned,
       ROUND(100.0 * r.returned / SUM(s.revenue), 2) AS return_rate_pct
FROM sales s
JOIN (SELECT CASE WHEN month <= '2010-11' THEN 'Y1 Dec09-Nov10' WHEN month <= '2011-11' THEN 'Y2 Dec10-Nov11' ELSE 'Dec 2011 (partial)' END AS period,
             SUM(revenue_returned) AS returned FROM returns GROUP BY 1) r
  ON r.period = CASE WHEN s.month <= '2010-11' THEN 'Y1 Dec09-Nov10' WHEN s.month <= '2011-11' THEN 'Y2 Dec10-Nov11' ELSE 'Dec 2011 (partial)' END
GROUP BY 1, r.returned ORDER BY 1;

-- 08b The largest single cancellations: outliers that distort product rankings if not netted out.
SELECT invoice, stock_code, description, qty_returned, ROUND(revenue_returned,0) AS revenue_returned, month, country
FROM returns ORDER BY revenue_returned DESC LIMIT 5;
