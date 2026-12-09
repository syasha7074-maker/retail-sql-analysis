-- 01 Data quality and validation: profile the raw table before trusting any number.
-- Each row is one invoice line. Invoices starting with 'C' are cancellations.

-- 1a. Overall profile
SELECT COUNT(*)                         AS total_lines,
       COUNT(DISTINCT invoice)          AS invoices,
       COUNT(DISTINCT stock_code)       AS products,
       COUNT(DISTINCT customer_id)      AS customers,
       COUNT(DISTINCT country)          AS countries,
       MIN(invoice_date)                AS first_date,
       MAX(invoice_date)                AS last_date
FROM transactions;

-- 1b. Issues that would distort revenue if left in
SELECT 'cancellation lines'          AS issue, COUNT(*) AS line_count FROM transactions WHERE invoice LIKE 'C%'
UNION ALL SELECT 'missing customer id',      COUNT(*) FROM transactions WHERE customer_id IS NULL
UNION ALL SELECT 'zero or negative price',   COUNT(*) FROM transactions WHERE unit_price <= 0
UNION ALL SELECT 'negative qty, not cancel', COUNT(*) FROM transactions WHERE quantity < 0 AND invoice NOT LIKE 'C%'
UNION ALL SELECT 'non-product codes',        COUNT(*) FROM transactions
          WHERE stock_code IN ('POST','DOT','M','D','C2','BANK CHARGES','AMAZONFEE','ADJUST','ADJUST2','TEST001','TEST002','PADS','B','S','CRUK','m')
UNION ALL SELECT 'exact duplicate lines',    COUNT(*) - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM transactions)) FROM transactions;
