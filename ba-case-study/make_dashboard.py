"""One-page returns dashboard from results/*.csv -> dashboard.png"""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, INK, INK2, GRID = "#257de0", "#f47230", "#1a1a1a", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
q1 = pd.read_csv("results/q1_headline_vs_everyday.csv")
q2 = pd.read_csv("results/q2_size_bands.csv")
q3 = pd.read_csv("results/q3_monthly_rates.csv")
q4 = pd.read_csv("results/q4_top_returned_products.csv")

fig = plt.figure(figsize=(14, 9.2), dpi=150)
gs = fig.add_gridspec(3, 2, height_ratios=[0.55, 2.2, 2.2], hspace=0.55, wspace=0.42)
fig.suptitle("Returns & Cancellations: the headline rate rose, but everyday returns fell",
             x=0.06, ha="left", fontsize=16, fontweight="bold", color=INK, y=0.985)
fig.text(0.06, 0.935, "UK online gift wholesaler, Dec 2009 - Nov 2011 (public Online Retail II data). "
         "Return rate = value cancelled / gross sales. Large = cancellation invoice of GBP 1,000+.",
         fontsize=9.5, color=INK2)

# KPI row
kpis = [("Headline return rate", f"{q1.headline_rate_pct[0]:.2f}% -> {q1.headline_rate_pct[1]:.2f}%", "Y1 -> Y2"),
        ("Everyday return rate", f"{q1.everyday_rate_pct[0]:.2f}% -> {q1.everyday_rate_pct[1]:.2f}%", "excluding large cancellations"),
        ("Large cancellations", f"{int(q2.invoices[2:].sum())} invoices", f"{q2.pct_invoices[2:].sum():.1f}% of invoices, {q2.pct_value[2:].sum():.1f}% of value"),
        ("Data gaps", "0 reason codes", "no link to original order; 352 lines with no customer")]
ax = fig.add_subplot(gs[0, :]); ax.axis("off")
for i, (lab, val, sub) in enumerate(kpis):
    x = i / 4
    ax.text(x, 0.95, lab, fontsize=9.5, color=INK2, transform=ax.transAxes, va="top")
    ax.text(x, 0.55, val, fontsize=17, fontweight="bold", color=INK, transform=ax.transAxes, va="top")
    ax.text(x, -0.05, sub, fontsize=8.5, color=INK2, transform=ax.transAxes, va="top")

# A: monthly rates
ax = fig.add_subplot(gs[1, :])
x = range(len(q3))
ax.plot(x, q3.headline_rate_pct, color=ORANGE, lw=2, marker="o", ms=4, label="Headline (all cancellations)")
ax.plot(x, q3.everyday_rate_pct, color=BLUE, lw=2, marker="o", ms=4, label="Everyday (excluding large cancellations)")
ax.legend(frameon=False, fontsize=9, loc="upper left")
jan = q3.index[q3.month == "2011-01"][0]
ax.annotate("Jan 2011: one cancelled bulk order\n(74,215 storage jars, GBP 77K)", (jan, q3.headline_rate_pct[jan]),
            xytext=(jan + 1.2, 11.5), fontsize=8.5, color=INK2, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
ax.set_xticks(list(x)[::2]); ax.set_xticklabels(q3.month[::2], rotation=0, fontsize=8)
ax.set_ylabel("Return rate (%)"); ax.set_ylim(0, 15)
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("A. Monthly return rate: spikes come from a few large cancellations", loc="left", fontsize=11, fontweight="bold", color=INK)

# B: size bands
ax = fig.add_subplot(gs[2, 0])
labels = ["Under 100", "100-999", "1,000-9,999", "10,000+"]
import numpy as np
xi = np.arange(4); w = 0.38
b1 = ax.bar(xi - w/2 - 0.01, q2.pct_invoices, w, color=BLUE, label="Share of cancellation invoices")
b2 = ax.bar(xi + w/2 + 0.01, q2.pct_value, w, color=ORANGE, label="Share of value cancelled")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 1.5, f"{b.get_height():.1f}%", ha="center", fontsize=8, color=INK)
ax.set_xticks(xi); ax.set_xticklabels(labels); ax.set_xlabel("Cancellation invoice size (GBP)")
ax.set_ylabel("% of total"); ax.set_ylim(0, 105)
ax.legend(frameon=False, fontsize=8.5, loc="upper right")
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("B. 0.9% of cancellations carry 49% of the value", loc="left", fontsize=11, fontweight="bold", color=INK)

# C: product return rates
ax = fig.add_subplot(gs[2, 1])
d = q4.sort_values("return_rate_pct")
names = [s.title().replace("White Hanging Heart T-Light Holder","Hanging Heart T-Light")[:34] for s in d.description]
cols = [ORANGE if r >= 20 else BLUE for r in d.return_rate_pct]
ax.barh(names, d.return_rate_pct, color=cols, height=0.6)
for i, (r, n) in enumerate(zip(d.return_rate_pct, d.return_invoices)):
    ax.text(r + 0.6, i, f"{r:.1f}%  ({n} returns)", va="center", fontsize=8, color=INK)
ax.set_xlabel("Return rate (% of product's gross sales)"); ax.set_xlim(0, 48)
ax.tick_params(axis="y", labelsize=8)
ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("C. Most-returned products: cherry lights stand out", loc="left", fontsize=11, fontweight="bold", color=INK)

fig.savefig("dashboard.png", bbox_inches="tight", facecolor="white")
print("saved")
