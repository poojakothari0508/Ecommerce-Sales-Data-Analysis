# E-commerce Sales Data Analysis

## Project overview
An end-to-end, portfolio-ready data analytics project using a **synthetic e-commerce dataset**. The project demonstrates data cleaning, exploratory data analysis (EDA), SQL business queries, KPI calculation, and visual reporting.

> **Data note:** `data.csv` is artificially generated sample data for learning and portfolio demonstration. It is not real company/customer data and should not be presented as actual business results.

## Business questions
1. What are total revenue, total profit, and total orders?
2. Which product categories generate the most revenue and profit?
3. How do revenue and profit change month by month?
4. Which regions contribute the most revenue?
5. Which products sell the most units?
6. What payment methods are most commonly used?
7. Which customers have the highest lifetime revenue in this sample?

## Repository structure
```text
Ecommerce-Sales-Data-Analysis/
├── data.csv
├── analysis.py
├── sql_queries.sql
├── requirements.txt
├── .gitignore
├── README.md
└── outputs/
    └── (charts and cleaned data generated when analysis.py runs)
```

## Tools
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQL (compatible with SQLite with minor date-function differences)

## Run locally
1. Clone or download this repository.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python analysis.py
   ```
5. Find generated charts and cleaned data in `outputs/`.

## SQL practice
Open `sql_queries.sql` and run the queries against a table named `sales`. You can import `data.csv` into SQLite, MySQL, or PostgreSQL. Some date functions may need small syntax changes depending on the database.

## Key methodology
- Parse dates and validate numeric columns.
- Identify missing values and duplicate order IDs.
- Create month-level reporting fields.
- Calculate revenue, cost, profit, order, and customer KPIs.
- Aggregate performance by month, category, region, product, and customer.
- Generate charts to communicate findings.

## Important before publishing
This project is a learning demonstration using synthetic data. Run the analysis yourself, inspect the output charts, and be prepared to explain each step in an interview. Do not claim that the synthetic figures represent a real business.
