-- 02 Clean views used by every later query. Rules come from 01_data_quality.sql.
DROP VIEW IF EXISTS sales;
CREATE VIEW sales AS
SELECT DISTINCT                                     -- drop exact duplicate lines
       invoice, stock_code, description, quantity, unit_price,
       quantity * unit_price                        AS revenue,
       invoice_date,
       substr(invoice_date, 1, 7)                   AS month,
       customer_id, country
FROM transactions
WHERE invoice NOT LIKE 'C%'                         -- no cancellations
  AND quantity > 0 AND unit_price > 0               -- no adjustments or freebies
  AND stock_code NOT IN ('POST','DOT','M','D','C2','BANK CHARGES','AMAZONFEE','ADJUST','ADJUST2','TEST001','TEST002','PADS','B','S','CRUK','m');

DROP VIEW IF EXISTS returns;
CREATE VIEW returns AS
SELECT invoice, stock_code, description, -quantity AS qty_returned,
       -quantity * unit_price AS revenue_returned, substr(invoice_date,1,7) AS month,
       customer_id, country
FROM transactions
WHERE invoice LIKE 'C%' AND quantity < 0
  AND stock_code NOT IN ('POST','DOT','M','D','C2','BANK CHARGES','AMAZONFEE','ADJUST','ADJUST2','TEST001','TEST002','PADS','B','S','CRUK','m');
