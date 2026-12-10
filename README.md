# Retail Sales Performance Analysis (SQL)

By Yash Shimpi · [LinkedIn](https://linkedin.com/in/yash-shimpi-7a4842250)

Wholesale and retail performance analysis of 1,067,371 real transaction lines from a UK online gift-ware wholesaler (Online Retail II, UCI Machine Learning Repository; Chen, 2012; CC BY 4.0). Dec 2009 – Dec 2011, 5,942 customers, 43 countries, 5,304 products.

Built with SQL (SQLite: CTEs, window functions, views), Python (pandas) and matplotlib. ![Dashboard](dashboard.png)

> **Also in this repo:** a [Business Analyst case study on returns & cancellations](ba-case-study/) built on the same data: requirements document, process maps, user stories, UAT test plan and traceability matrix.

## How to run

```
pip install rdata pandas matplotlib
python build_db.py        # 1. raw data -> retail.db (table: transactions)
python run_analysis.py    # 2. runs sql/01..08, writes results/*.csv
python make_dashboard.py  # 3. dashboard.png / dashboard.pdf
```

## What each SQL file does

| File | Question it answers | SQL techniques |
|---|---|---|
| `01_data_quality.sql` | Can the raw data be trusted? What would distort revenue? | profiling, UNION ALL checks, duplicate detection |
| `02_clean_views.sql` | Clean `sales` and `returns` views every later query uses | views, filtering rules, SELECT DISTINCT |
| `03_monthly_trends.sql` | Monthly revenue, orders, units, customers, average order value, year over year | CTE, `LAG(…, 12)` window |
| `04_market_performance.sql` | Revenue share and growth by country (market) | conditional aggregation, `SUM() OVER ()` share |
| `05_product_concentration.sql` | How few products drive revenue (Pareto), net of returns | LEFT JOIN, running total window, `ROW_NUMBER()` |
| `06_customer_segments.sql` | Wholesale vs. smaller buyers: size, revenue share, repeat rate | CTE, CASE segmentation, share of total |
| `07_price_promotions.sql` | Do lines priced below a product's usual price sell more units? | `ROW_NUMBER() OVER (PARTITION BY …)` to find each product's usual price |
| `08_returns.sql` | Return (cancellation) rate by year, and the biggest single cancellations | joins on derived periods, ranking |

## Findings

1. **Data validation came first.** Of 1,067,371 raw lines, 63,954 (6.0%) were excluded from sales: 19,494 cancellation lines, 34,335 exact duplicates, 6,207 zero or negative prices, 5,830 fee or adjustment codes (postage, bank charges, Amazon fees), and 3,457 negative-quantity adjustments (some lines fail more than one check). Another 243,007 lines have no customer ID; they count in sales but not in customer analysis.
2. **Two cancelled bulk orders would have distorted the product ranking.** An 80,995-unit order (Dec 2011, £168K) and a 74,215-unit order (Jan 2011, £77K) were cancelled right after being placed. Ranking products on net revenue (sales minus returns) removes them.
3. **Flat growth, strong seasonality.** Gross sales were £9.63M in Dec 2010 – Nov 2011, up 2.5% on the prior 12 months (£9.40M), while orders fell 4.0% (19,743 to 18,957). Growth came from bigger orders: average order value rose from about £476 to £508. Sep–Nov made up 37% of the year's sales; Nov 2011 peaked at £1.45M.
4. **The UK is 85% of sales and flat (+0.9%).** Growth came from export markets: France +41%, Australia +365% (from a small base), Spain +32%, Switzerland +30%. Ireland (EIRE), the third-largest market, fell 25%: an account worth a closer look.
5. **Revenue is concentrated.** The top 20% of products (976 of 4,881) drive 78% of net revenue.
6. **Wholesale buyers matter most per head.** Customers averaging £1,000+ per order are 4% of identified customers (214) but 29% of revenue, ordering 10.5 times on average.
7. **Price breaks drive volume.** Lines priced 5%+ below a product's usual price averaged 57 units per line vs. 8 at the usual price, and made up 34% of revenue. The data has no promotion flag, so this mostly reflects volume (wholesale) pricing rather than promotions.
8. **Returns rose** from 2.6% of gross sales to 3.2% year over year.

## Recommendations (what I would tell a commercial team)

- Protect the top ~1,000 products: inventory and pricing changes there move 78% of revenue.
- Investigate the Ireland decline before Q4: one or two accounts likely explain it (the market has 3 customers).
- Double down on France and Australia, which are growing fast from a small base.
- Plan stock and staffing for Sep–Nov, which carries over a third of annual sales.
- Track the rising return rate monthly by product to catch quality or listing problems early.

## Limits

- One company, 2009–2011, in pounds sterling; not a current market picture.
- "Wholesale" here is a segment defined by average order value, not a label in the data.
- No promotion, cost or inventory fields, so no margin or true sell-through-against-stock analysis.
