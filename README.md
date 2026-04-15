# 🍁 Maple Leaf Cafe — Sales Analytics Dashboard

> Data analytics project analyzing 46,000+ POS transactions across 3 GTA locations for a Canadian small-business cafe chain.

![Python](https://img.shields.io/badge/Python-3.12-blue) ![Pandas](https://img.shields.io/badge/Pandas-2.x-green) ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange) ![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📋 Project Overview

**Client:** Maple Leaf Cafe (fictional small-business cafe, 3 locations in GTA)  
**Objective:** Identify revenue drivers, optimize product mix, and improve operational efficiency through data-driven insights.  
**Data Period:** January 1 – December 31, 2024  
**Records:** 46,958 point-of-sale transactions

### Business Questions Answered
1. Which location generates the most revenue, and what drives differences?
2. What are the peak sales hours and days across locations?
3. Which product categories and items contribute most to revenue?
4. How do payment preferences vary, and what does that mean for operations?
5. What seasonal patterns should inform staffing and inventory?

---

## 🔑 Key Findings

| Metric | Value |
|--------|-------|
| Total Revenue | $422,046 CAD |
| Avg Order Value | $8.99 |
| Customer Rating | 4.45 / 5.0 |
| Top Location | Downtown Toronto (43% of revenue) |
| Top Product | Chicken Caesar Sandwich |
| Peak Hour | 12:00 PM (lunch rush) |
| Digital Payment | 85% of transactions |

### Strategic Recommendations
- **Staffing:** Increase coverage during 7–9 AM and 12–1 PM peak windows
- **Product Mix:** Expand sandwich menu — highest AOV category ($10.25)
- **Markham Location:** Invest in marketing to close the revenue gap with other locations
- **Payment:** Consider removing cash handling to reduce costs (only 15% of transactions)
- **Seasonal:** Prepare inventory ramp-up for December holiday surge (+25% vs baseline)

---

## 📊 Visualizations

### Monthly Revenue Trend
![Monthly Revenue](visuals/01_monthly_revenue.png)

### Revenue by Location
![Location Revenue](visuals/02_revenue_by_location.png)

### Category Performance
![Categories](visuals/03_category_performance.png)

### Hourly Sales Heatmap
![Heatmap](visuals/04_hourly_heatmap.png)

### Top 15 Products
![Top Products](visuals/05_top_products.png)

### Payment Methods
![Payments](visuals/06_payment_methods.png)

### Customer Ratings
![Ratings](visuals/07_customer_ratings.png)

### Daily Trend with Moving Averages
![Daily Trend](visuals/08_daily_trend.png)

### Basket Size Distribution
![Basket Size](visuals/09_basket_size.png)

---

## 🛠️ Tech Stack

- **Python 3.12** — Core language
- **Pandas** — Data manipulation & aggregation
- **Matplotlib / Seaborn** — Statistical visualization
- **NumPy** — Numerical operations

---

## 📂 Project Structure

```
project1-maple-cafe-sales/
├── README.md
├── data/
│   ├── maple_cafe_transactions_2024.csv    # Raw transaction data (46K rows)
│   └── executive_summary.csv               # KPI summary table
├── src/
│   ├── generate_data.py                    # Synthetic data generation
│   └── analysis.py                         # Full EDA + visualization pipeline
├── visuals/
│   ├── 01_monthly_revenue.png
│   ├── 02_revenue_by_location.png
│   ├── 03_category_performance.png
│   ├── 04_hourly_heatmap.png
│   ├── 05_top_products.png
│   ├── 06_payment_methods.png
│   ├── 07_customer_ratings.png
│   ├── 08_daily_trend.png
│   └── 09_basket_size.png
└── docs/
    └── Maple_Leaf_Cafe_Report.docx         # Executive report
```

## 🚀 How to Run

```bash
pip install pandas matplotlib seaborn numpy
python src/generate_data.py
python src/analysis.py
```

---

## 👤 Author

Data Analytics Portfolio Project — Demonstrating skills in Python, data wrangling, exploratory data analysis, business intelligence, and data visualization for Canadian small-business contexts.
