# 📈 Sales Analytics Dashboard

A Python-based sales analytics project that reads sales data, performs analysis, and generates visual charts for business reporting and decision-making.

---

## 📌 Problem Statement

Sales teams need a clear view of revenue trends, top products, and regional performance to make faster, data-backed decisions. Raw CSV data is hard to interpret without structure and visuals.

## 🔨 What I Built

An automated sales analysis script that:
- Loads and processes sales data from CSV
- Calculates summary stats (total sales, profit, orders, avg order value)
- Breaks down sales by **month**, **product**, **region**, and **category**
- Generates a **4-panel dashboard chart** with trend lines, bar charts, and pie chart

## 🛠️ Technologies Used

| Tool       | Purpose                        |
|------------|-------------------------------|
| Python     | Core programming language      |
| pandas     | Data loading, cleaning, analysis |
| matplotlib | Chart generation and visualization |
| CSV        | Data source (sales_data.csv)   |

## 📂 Project Structure

```
1_sales_dashboard/
│
├── sales_data.csv       ← Raw sales dataset (93 records, 2024)
├── sales_analysis.py    ← Main analysis and charting script
├── charts/              ← Output folder for generated charts
│   └── sales_dashboard.png
└── README.md
```

## ▶️ How to Run

1. Make sure Python is installed
2. Install dependencies:
   ```bash
   pip install pandas matplotlib openpyxl
   ```
3. Run the script:
   ```bash
   python sales_analysis.py
   ```
4. Output will print in terminal + chart saved in `charts/` folder

## 📊 Final Output

- Terminal summary: total sales, profit, monthly breakdown, top products, region share
- Chart image: `charts/sales_dashboard.png` with 4 panels:
  - Monthly Sales Trend (line chart)
  - Product-wise Sales (bar chart)
  - Region-wise Sales Share (pie chart)
  - Sales vs Profit by Category (grouped bar)

## 💡 What I Learned

- Data cleaning and grouping with pandas
- Visualizing business metrics using matplotlib
- Structuring analysis scripts for readability and reuse
- Thinking about what metrics matter most for business decisions

---

**Author:** G. Sai Kiran | B.Tech ECE, IIIT Sri City
