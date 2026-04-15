"""
Maple Leaf Cafe - Sales Analytics Dashboard
============================================
Analysis of 2024 transaction data across 3 GTA locations.
Provides insights on revenue trends, product performance,
customer behavior, and operational optimization.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import datetime

plt.rcParams.update({
    'figure.facecolor': '#0f1117',
    'axes.facecolor': '#1a1d29',
    'axes.edgecolor': '#2d3348',
    'text.color': '#e0e0e0',
    'axes.labelcolor': '#e0e0e0',
    'xtick.color': '#a0a0a0',
    'ytick.color': '#a0a0a0',
    'grid.color': '#2d3348',
    'font.family': 'sans-serif',
    'font.size': 11
})

COLORS = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#feca57',
          '#ff9ff3', '#54a0ff', '#5f27cd', '#01a3a4', '#f368e0']

df = pd.read_csv('data/maple_cafe_transactions_2024.csv')
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
df['month_name'] = df['date'].dt.strftime('%b')
df['weekday'] = df['date'].dt.day_name()
df['hour'] = df['time'].str[:2].astype(int)
df['week'] = df['date'].dt.isocalendar().week.astype(int)

OUT = 'visuals/'

# ── 1. Executive KPI Summary ─────────────────────────────────────────
total_revenue = df['total_amount'].sum()
total_txn = len(df)
avg_order = df['total_amount'].mean()
avg_rating = df['customer_rating'].mean()
unique_days = df['date'].nunique()

print("=" * 60)
print("MAPLE LEAF CAFE - 2024 EXECUTIVE SUMMARY")
print("=" * 60)
print(f"Total Revenue:        ${total_revenue:,.2f}")
print(f"Total Transactions:   {total_txn:,}")
print(f"Avg Order Value:      ${avg_order:.2f}")
print(f"Avg Customer Rating:  {avg_rating:.2f}/5.0")
print(f"Operating Days:       {unique_days}")
print(f"Daily Avg Revenue:    ${total_revenue/unique_days:,.2f}")
print("=" * 60)

# ── 2. Monthly Revenue Trend ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
monthly = df.groupby('month')['total_amount'].sum().reset_index()
monthly['month_name'] = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

bars = ax.bar(monthly['month_name'], monthly['total_amount'], color=COLORS[1], 
              width=0.6, edgecolor='#1a1d29', linewidth=1.5, zorder=3)
ax.plot(monthly['month_name'], monthly['total_amount'], 'o-', color=COLORS[0], 
        markersize=8, linewidth=2, zorder=4)

for bar, val in zip(bars, monthly['total_amount']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1500, 
            f'${val/1000:.0f}K', ha='center', fontsize=9, color='#e0e0e0', fontweight='bold')

ax.set_title('Monthly Revenue Trend - 2024', fontsize=16, fontweight='bold', pad=20, color='#ffffff')
ax.set_ylabel('Revenue (CAD)', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.grid(axis='y', alpha=0.3, zorder=0)
ax.set_axisbelow(True)
plt.tight_layout()
plt.savefig(f'{OUT}01_monthly_revenue.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 3. Revenue by Location ───────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

loc_rev = df.groupby('location')['total_amount'].sum().sort_values(ascending=False)
colors_loc = [COLORS[0], COLORS[1], COLORS[2]]
wedges, texts, autotexts = axes[0].pie(loc_rev, labels=loc_rev.index, autopct='%1.1f%%',
    colors=colors_loc, startangle=90, textprops={'color': '#e0e0e0', 'fontsize': 11})
for t in autotexts: t.set_fontweight('bold')
axes[0].set_title('Revenue Share by Location', fontsize=14, fontweight='bold', color='#ffffff')

loc_monthly = df.groupby(['month_name', 'location'])['total_amount'].sum().unstack()
loc_monthly = loc_monthly.reindex(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
for i, loc in enumerate(loc_monthly.columns):
    axes[1].plot(loc_monthly.index, loc_monthly[loc], 'o-', color=colors_loc[i], 
                 label=loc, linewidth=2, markersize=5)
axes[1].set_title('Monthly Revenue by Location', fontsize=14, fontweight='bold', color='#ffffff')
axes[1].legend(framealpha=0.3, facecolor='#1a1d29', edgecolor='#2d3348')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
axes[1].grid(alpha=0.3)
axes[1].tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(f'{OUT}02_revenue_by_location.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 4. Product Category Performance ──────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

cat_rev = df.groupby('category')['total_amount'].sum().sort_values(ascending=True)
axes[0].barh(cat_rev.index, cat_rev.values, color=[COLORS[i] for i in range(5)], edgecolor='#1a1d29')
axes[0].set_title('Revenue by Category', fontsize=14, fontweight='bold', color='#ffffff')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))

cat_qty = df.groupby('category')['quantity'].sum().sort_values(ascending=True)
axes[1].barh(cat_qty.index, cat_qty.values, color=[COLORS[i] for i in range(5)], edgecolor='#1a1d29')
axes[1].set_title('Units Sold by Category', fontsize=14, fontweight='bold', color='#ffffff')
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x/1000:.0f}K'))

cat_avg = df.groupby('category')['total_amount'].mean().sort_values(ascending=True)
axes[2].barh(cat_avg.index, cat_avg.values, color=[COLORS[i] for i in range(5)], edgecolor='#1a1d29')
axes[2].set_title('Avg Order Value by Category', fontsize=14, fontweight='bold', color='#ffffff')
axes[2].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:.2f}'))

for ax in axes:
    ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}03_category_performance.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 5. Hourly Sales Heatmap ──────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
heatmap_data = df.groupby(['weekday', 'hour'])['total_amount'].sum().unstack(fill_value=0)
heatmap_data = heatmap_data.reindex(day_order)

sns.heatmap(heatmap_data, cmap='YlOrRd', ax=ax, linewidths=0.5, linecolor='#1a1d29',
            cbar_kws={'label': 'Revenue (CAD)', 'format': mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K')})
ax.set_title('Revenue Heatmap: Day of Week × Hour', fontsize=16, fontweight='bold', pad=20, color='#ffffff')
ax.set_xlabel('Hour of Day', fontsize=12)
ax.set_ylabel('')
plt.tight_layout()
plt.savefig(f'{OUT}04_hourly_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 6. Top Products ──────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
top15 = df.groupby('product')['total_amount'].sum().nlargest(15).sort_values()
bars = ax.barh(top15.index, top15.values, color=COLORS[3], edgecolor='#1a1d29', height=0.7)
for bar, val in zip(bars, top15.values):
    ax.text(val + 500, bar.get_y() + bar.get_height()/2, f'${val:,.0f}', 
            va='center', fontsize=9, color='#e0e0e0')
ax.set_title('Top 15 Products by Revenue', fontsize=16, fontweight='bold', pad=20, color='#ffffff')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}05_top_products.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 7. Payment Method Distribution ───────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

pay_counts = df['payment_method'].value_counts()
axes[0].pie(pay_counts, labels=pay_counts.index, autopct='%1.1f%%',
            colors=COLORS[:4], startangle=90, textprops={'color': '#e0e0e0'})
axes[0].set_title('Transaction Count by Payment', fontsize=14, fontweight='bold', color='#ffffff')

pay_rev = df.groupby('payment_method')['total_amount'].sum().sort_values(ascending=True)
axes[1].barh(pay_rev.index, pay_rev.values, color=COLORS[:4], edgecolor='#1a1d29')
axes[1].set_title('Revenue by Payment Method', fontsize=14, fontweight='bold', color='#ffffff')
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
axes[1].grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}06_payment_methods.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 8. Customer Rating Analysis ──────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

rated = df.dropna(subset=['customer_rating'])
rating_dist = rated['customer_rating'].value_counts().sort_index()
axes[0].bar(rating_dist.index.astype(str), rating_dist.values, color=[COLORS[0], COLORS[4], COLORS[1]], 
            edgecolor='#1a1d29', width=0.5)
axes[0].set_title('Rating Distribution', fontsize=14, fontweight='bold', color='#ffffff')
axes[0].set_xlabel('Rating')
axes[0].set_ylabel('Count')

rating_by_loc = rated.groupby('location')['customer_rating'].mean().sort_values()
axes[1].barh(rating_by_loc.index, rating_by_loc.values, color=colors_loc, edgecolor='#1a1d29')
axes[1].set_xlim(4.0, 5.0)
axes[1].set_title('Avg Rating by Location', fontsize=14, fontweight='bold', color='#ffffff')
for i, (loc, val) in enumerate(rating_by_loc.items()):
    axes[1].text(val + 0.01, i, f'{val:.2f}', va='center', fontsize=11, color='#e0e0e0')
plt.tight_layout()
plt.savefig(f'{OUT}07_customer_ratings.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 9. Weekly Trend with Rolling Average ─────────────────────────────
fig, ax = plt.subplots(figsize=(14, 5))
daily = df.groupby('date')['total_amount'].sum().reset_index()
daily['rolling_7'] = daily['total_amount'].rolling(7).mean()
daily['rolling_30'] = daily['total_amount'].rolling(30).mean()

ax.fill_between(daily['date'], daily['total_amount'], alpha=0.15, color=COLORS[2])
ax.plot(daily['date'], daily['total_amount'], alpha=0.3, color=COLORS[2], linewidth=0.5, label='Daily')
ax.plot(daily['date'], daily['rolling_7'], color=COLORS[0], linewidth=1.5, label='7-day MA')
ax.plot(daily['date'], daily['rolling_30'], color=COLORS[4], linewidth=2.5, label='30-day MA')
ax.set_title('Daily Revenue with Moving Averages', fontsize=16, fontweight='bold', pad=20, color='#ffffff')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.1f}K'))
ax.legend(framealpha=0.3, facecolor='#1a1d29', edgecolor='#2d3348')
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}08_daily_trend.png', dpi=150, bbox_inches='tight')
plt.close()

# ── 10. Basket Size Analysis ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
qty_dist = df['quantity'].value_counts().sort_index()
ax.bar(qty_dist.index.astype(str), qty_dist.values, color=[COLORS[1], COLORS[4], COLORS[0]], 
       edgecolor='#1a1d29', width=0.5)
for i, (q, v) in enumerate(qty_dist.items()):
    ax.text(i, v + 300, f'{v/len(df)*100:.1f}%', ha='center', fontsize=12, color='#e0e0e0', fontweight='bold')
ax.set_title('Order Quantity Distribution', fontsize=16, fontweight='bold', pad=20, color='#ffffff')
ax.set_xlabel('Items per Order')
ax.set_ylabel('Number of Orders')
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(f'{OUT}09_basket_size.png', dpi=150, bbox_inches='tight')
plt.close()

print("\nAll 9 visualizations saved to visuals/")

# ── Save summary stats to CSV ────────────────────────────────────────
summary = {
    'Metric': ['Total Revenue', 'Total Transactions', 'Avg Order Value', 'Avg Rating',
               'Top Location', 'Top Category', 'Top Product', 'Peak Hour', 'Peak Day',
               'Digital Payment %'],
    'Value': [
        f'${total_revenue:,.2f}',
        f'{total_txn:,}',
        f'${avg_order:.2f}',
        f'{avg_rating:.2f}',
        df.groupby('location')['total_amount'].sum().idxmax(),
        df.groupby('category')['total_amount'].sum().idxmax(),
        df.groupby('product')['total_amount'].sum().idxmax(),
        f"{df.groupby('hour')['total_amount'].sum().idxmax()}:00",
        df.groupby('weekday')['total_amount'].sum().idxmax(),
        f"{(df['payment_method'].isin(['Interac Debit', 'Credit Card', 'Mobile Pay']).sum()/len(df)*100):.1f}%"
    ]
}
pd.DataFrame(summary).to_csv('data/executive_summary.csv', index=False)
print("Executive summary saved to data/executive_summary.csv")
