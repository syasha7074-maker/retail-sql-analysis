"""Build a one-page dashboard (PNG + PDF) from the CSVs in results/."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

R = Path(__file__).parent / "results"
BLUE, ORANGE, RED, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#ec4647", "#c8c8c8", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.titlesize": 10.5, "axes.titleweight": "bold",
                     "axes.titlecolor": INK, "axes.titlelocation": "left", "axes.spines.top": False, "axes.spines.right": False})
gbp = FuncFormatter(lambda v, _: f"£{v/1e6:.1f}M" if v >= 1e6 else f"£{v/1e3:.0f}K")

m = pd.read_csv(R / "03_monthly_trends.csv")
mk = pd.read_csv(R / "04_market_performance.csv")
p = pd.read_csv(R / "05_product_concentration.csv")
seg = pd.read_csv(R / "06_customer_segments.csv")
pr = pd.read_csv(R / "07_price_promotions.csv")
ret = pd.read_csv(R / "08_returns.csv")
dq = pd.read_csv(R / "01_data_quality_2.csv")

y1 = m[(m.month >= "2009-12") & (m.month <= "2010-11")].reset_index(drop=True)
y2 = m[(m.month >= "2010-12") & (m.month <= "2011-11")].reset_index(drop=True)
rev1, rev2 = y1.revenue.sum(), y2.revenue.sum()
import sqlite3
_c = sqlite3.connect(Path(__file__).parent / "retail.db")
excluded = 1067371 - _c.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
rr2 = ret[ret.period.str.startswith("Y2")].return_rate_pct.iloc[0]

fig = plt.figure(figsize=(16, 10), dpi=110, facecolor="white")
gs = fig.add_gridspec(3, 3, height_ratios=[0.36, 1, 1], hspace=0.5, wspace=0.28, left=0.05, right=0.98, top=0.9, bottom=0.07)
fig.text(0.05, 0.955, "Online Retail II · Wholesale Sales Performance", fontsize=17, fontweight="bold", color=INK)
fig.text(0.05, 0.928, "1,067,371 transaction lines · 5,942 customers · 43 countries · Dec 2009 – Dec 2011 · UK gift-ware wholesaler (UCI dataset)  |  Analysis: SQL (SQLite) by Yash Shimpi",
         fontsize=9.5, color=INK2)

# KPI tiles
kpis = [("£%.2fM" % (rev2 / 1e6), "Gross sales, Dec 2010 – Nov 2011", f"{100*(rev2-rev1)/rev1:+.1f}% vs prior 12 months"),
        (f"{y2.orders.sum():,}", "Orders, same period", f"{100*(y2.orders.sum()-y1.orders.sum())/y1.orders.sum():+.1f}% vs prior 12 months"),
        (f"{rr2:.1f}%", "Return rate (cancellations ÷ gross)", "up from %.1f%% the year before" % ret[ret.period.str.startswith('Y1')].return_rate_pct.iloc[0]),
        (f"{excluded:,}", "Raw lines excluded after validation", f"{100*excluded/1067371:.1f}%: cancellations, duplicates, bad prices, fees")]
tile_gs = gs[0, :].subgridspec(1, 4, wspace=0.12)
for i, (big, lab, sub) in enumerate(kpis):
    ax = fig.add_subplot(tile_gs[0, i]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="#f6f8fb", edgecolor=GRID, lw=1))
    ax.text(0.06, 0.62, big, fontsize=21, fontweight="bold", color=INK, transform=ax.transAxes, va="center")
    ax.text(0.06, 0.32, lab, fontsize=9.5, color=INK, transform=ax.transAxes)
    ax.text(0.06, 0.13, sub, fontsize=8.5, color=INK2, transform=ax.transAxes)

# 1 monthly revenue, year over year
ax = fig.add_subplot(gs[1, :2])
lbl = pd.to_datetime(y2.month).dt.strftime("%b")
ax.plot(lbl, y1.revenue, color=ORANGE, lw=2, marker="o", ms=4, label="Dec 2009 – Nov 2010")
ax.plot(lbl, y2.revenue, color=BLUE, lw=2, marker="o", ms=4, label="Dec 2010 – Nov 2011")
ax.yaxis.set_major_formatter(gbp); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_ylim(0)
ax.set_title("Monthly gross sales: a strong Sep–Nov holiday peak both years")
ax.legend(frameon=False, loc="upper left")
ax.annotate(f"Nov 2011 peak £{y2.revenue.iloc[-1]/1e6:.2f}M", (11, y2.revenue.iloc[-1]), xytext=(-150, -6), textcoords="offset points", color=INK, fontsize=8.5,
            arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))

# 2 market growth (diverging)
ax = fig.add_subplot(gs[1, 2])
top = mk[mk.country != "United Kingdom"].head(7).iloc[::-1]
ax.barh(top.country, top.yoy_pct, color=[BLUE if v >= 0 else RED for v in top.yoy_pct], height=0.62)
ax.axvline(0, color=INK2, lw=0.8); ax.grid(axis="x", color=GRID, lw=0.8)
for y, (v, s) in enumerate(zip(top.yoy_pct, top.share_y2_pct)):
    ax.text(max(v, 0) + 8, y, f"{v:+.0f}%  ({s:.1f}% share)", va="center", ha="left", fontsize=8, color=INK)
ax.set_xlim(min(-40, top.yoy_pct.min() - 10), top.yoy_pct.max() * 1.55); ax.set_xlabel("Year-over-year change in sales")
uk = mk[mk.country == "United Kingdom"].iloc[0]
ax.set_title(f"Top 7 export markets (UK = {uk.share_y2_pct:.0f}% of sales, {uk.yoy_pct:+.1f}%)")

# 3 Pareto
ax = fig.add_subplot(gs[2, 0])
x = 100 * p.rnk / p.n_products
ax.plot(x, p.cum_share_pct, color=BLUE, lw=2)
k = int(len(p) * 0.2); v20 = p.cum_share_pct.iloc[k - 1]
ax.plot([20, 20, 0], [0, v20, v20], color=INK2, lw=0.8, ls="--")
ax.text(22, v20 - 9, f"Top 20% of products ({k:,})\n= {v20:.0f}% of net revenue", fontsize=8.5, color=INK)
ax.set_xlim(0, 100); ax.set_ylim(0, 102); ax.grid(color=GRID, lw=0.8)
ax.set_xlabel("% of products, ranked by net revenue"); ax.set_ylabel("Cumulative % of net revenue")
ax.set_title("Product concentration (net of returns)")

# 4 customer segments
ax = fig.add_subplot(gs[2, 1])
names = ["Wholesale\n(avg order ≥ £1K)", "Mid\n(£300–999)", "Small\n(< £300)"]
cust_share = 100 * seg.customers / seg.customers.sum()
xi = range(3); w = 0.36
ax.bar([i - w/2 - 0.01 for i in xi], cust_share, w, color=GRAY, label="% of customers")
ax.bar([i + w/2 + 0.01 for i in xi], seg.revenue_share_pct, w, color=BLUE, label="% of revenue")
for i in xi:
    ax.text(i - w/2 - 0.01, cust_share[i] + 1, f"{cust_share[i]:.0f}%", ha="center", fontsize=8.5, color=INK)
    ax.text(i + w/2 + 0.01, seg.revenue_share_pct[i] + 1, f"{seg.revenue_share_pct[i]:.0f}%", ha="center", fontsize=8.5, color=INK)
ax.set_xticks(list(xi)); ax.set_xticklabels(names); ax.set_ylim(0, 72); ax.grid(axis="y", color=GRID, lw=0.8)
ax.legend(frameon=False, loc="upper left", ncol=2); ax.set_title(f"Wholesale buyers: {cust_share[0]:.0f}% of customers, {seg.revenue_share_pct[0]:.0f}% of revenue")

# 5 price bands
ax = fig.add_subplot(gs[2, 2])
order = ["above usual", "at usual price", "discounted (5%+ below usual)"]
pp = pr.set_index("price_band").loc[order]
ax.barh(["Above usual price", "At usual price", "5%+ below usual"], pp.avg_units_per_line, color=[GRAY, GRAY, BLUE], height=0.55)
for y, (u, s) in enumerate(zip(pp.avg_units_per_line, pp.revenue_share_pct)):
    ax.text(u + 1, y, f"{u:.0f} units/line · {s:.0f}% of revenue", va="center", fontsize=8.5, color=INK)
ax.set_xlim(0, 95); ax.grid(axis="x", color=GRID, lw=0.8); ax.set_xlabel("Average units per order line")
ax.set_title("Lower prices go with much bigger orders")

fig.text(0.05, 0.015, "Source: Online Retail II, UCI Machine Learning Repository (Chen, 2012; CC BY 4.0). Gross sales exclude cancellations, duplicates, zero prices and fee codes. "
         "'Usual price' = each product's most common unit price; the data has no promotion flag, so this is a volume-pricing proxy.", fontsize=7.5, color=INK2)
fig.savefig(Path(__file__).parent / "dashboard.png", facecolor="white")
fig.savefig(Path(__file__).parent / "dashboard.pdf", facecolor="white")
print("ok")
