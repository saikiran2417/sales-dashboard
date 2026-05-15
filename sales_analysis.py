# ============================================================
# Sales Analytics Dashboard
# Author : G. Sai Kiran
# Purpose: Analyze sales data and generate visual reports
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ── 1. LOAD DATA ─────────────────────────────────────────────
# Read the CSV file into a DataFrame
df = pd.read_csv("sales_data.csv")

# Convert the Date column to datetime format so we can extract month/year
df["Date"] = pd.to_datetime(df["Date"])

# Extract month number and month name from Date
df["Month_Num"] = df["Date"].dt.month
df["Month"] = df["Date"].dt.strftime("%b")   # Jan, Feb, Mar ...

print("=" * 55)
print("        SALES ANALYTICS DASHBOARD")
print("=" * 55)

# ── 2. SUMMARY STATS ─────────────────────────────────────────
total_sales   = df["Sales"].sum()
total_profit  = df["Profit"].sum()
total_orders  = df["Order_ID"].nunique()
avg_order_val = total_sales / total_orders

print(f"\n📦 Total Orders    : {total_orders}")
print(f"💰 Total Sales     : ₹{total_sales:,.0f}")
print(f"📈 Total Profit    : ₹{total_profit:,.0f}")
print(f"🧾 Avg Order Value : ₹{avg_order_val:,.0f}")

# ── 3. MONTHLY SALES ─────────────────────────────────────────
# Group sales by month, sort by month number
monthly = (df.groupby(["Month_Num", "Month"])["Sales"]
             .sum()
             .reset_index()
             .sort_values("Month_Num"))

print("\n📅 Monthly Sales:")
for _, row in monthly.iterrows():
    bar = "█" * int(row["Sales"] / 20000)   # simple text bar
    print(f"  {row['Month']:>3} | {bar:<30} ₹{row['Sales']:>10,.0f}")

# ── 4. TOP PRODUCTS ──────────────────────────────────────────
product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
print("\n🏆 Top Products by Sales:")
for product, sales in product_sales.items():
    print(f"  {product:<15}: ₹{sales:>10,.0f}")

# ── 5. REGION-WISE SALES ─────────────────────────────────────
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\n🗺️  Region-wise Sales:")
for region, sales in region_sales.items():
    print(f"  {region:<8}: ₹{sales:>10,.0f}")

# ── 6. CATEGORY BREAKDOWN ────────────────────────────────────
category = df.groupby("Category")[["Sales", "Profit"]].sum()
print("\n📂 Category Breakdown:")
print(category.to_string())

# ── 7. GENERATE CHARTS ───────────────────────────────────────
os.makedirs("charts", exist_ok=True)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Sales Analytics Dashboard — 2024", fontsize=16, fontweight="bold")

# Chart 1 — Monthly Sales Trend (line chart)
ax1 = axes[0, 0]
ax1.plot(monthly["Month"], monthly["Sales"], marker="o",
         color="#2563eb", linewidth=2, markersize=6)
ax1.fill_between(monthly["Month"], monthly["Sales"], alpha=0.15, color="#2563eb")
ax1.set_title("Monthly Sales Trend")
ax1.set_xlabel("Month")
ax1.set_ylabel("Sales (₹)")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax1.tick_params(axis="x", rotation=45)
ax1.grid(axis="y", linestyle="--", alpha=0.5)

# Chart 2 — Top Products (bar chart)
ax2 = axes[0, 1]
bars = ax2.bar(product_sales.index, product_sales.values,
               color=["#2563eb","#16a34a","#d97706","#7c3aed","#dc2626"])
ax2.set_title("Product-wise Total Sales")
ax2.set_xlabel("Product")
ax2.set_ylabel("Sales (₹)")
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax2.tick_params(axis="x", rotation=30)
for bar in bars:
    ax2.text(bar.get_x() + bar.get_width() / 2,
             bar.get_height() + 5000,
             f"₹{bar.get_height()/1000:.0f}K",
             ha="center", va="bottom", fontsize=8)

# Chart 3 — Region-wise Sales (pie chart)
ax3 = axes[1, 0]
colors = ["#2563eb", "#16a34a", "#d97706", "#7c3aed"]
wedges, texts, autotexts = ax3.pie(
    region_sales.values,
    labels=region_sales.index,
    autopct="%1.1f%%",
    colors=colors,
    startangle=90
)
ax3.set_title("Region-wise Sales Share")

# Chart 4 — Sales vs Profit by Category (grouped bar)
ax4 = axes[1, 1]
x = range(len(category))
width = 0.35
ax4.bar([i - width/2 for i in x], category["Sales"],
        width, label="Sales", color="#2563eb")
ax4.bar([i + width/2 for i in x], category["Profit"],
        width, label="Profit", color="#16a34a")
ax4.set_title("Sales vs Profit by Category")
ax4.set_xticks(list(x))
ax4.set_xticklabels(category.index)
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax4.legend()
ax4.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("charts/sales_dashboard.png", dpi=150, bbox_inches="tight")
print("\n✅ Dashboard chart saved → charts/sales_dashboard.png")
plt.show()

print("\n" + "=" * 55)
print("  Analysis complete. Check charts/ folder for visuals.")
print("=" * 55)
