-- E-commerce Sales Data Analysis
-- Import data.csv into a table named sales before running these queries.
-- SQLite-compatible examples. For MySQL/PostgreSQL, adjust date functions if needed.

-- 1. Overall business KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM sales;

-- 2. Monthly revenue and profit (SQLite)
SELECT
    strftime('%Y-%m', order_date) AS order_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- 3. Category performance
SELECT
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- 4. Region-wise performance
SELECT
    region,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY region
ORDER BY revenue DESC;

-- 5. Top 10 products by revenue
SELECT
    product,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 10;

-- 6. High-value customers
SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS order_count,
    ROUND(SUM(revenue), 2) AS customer_revenue
FROM sales
GROUP BY customer_id
HAVING SUM(revenue) > (
    SELECT AVG(customer_total)
    FROM (
        SELECT SUM(revenue) AS customer_total
        FROM sales
        GROUP BY customer_id
    )
)
ORDER BY customer_revenue DESC;

-- 7. Payment method distribution
SELECT
    COALESCE(payment_method, 'Unknown') AS payment_method,
    COUNT(*) AS transaction_count,
    ROUND(SUM(revenue), 2) AS revenue
FROM sales
GROUP BY COALESCE(payment_method, 'Unknown')
ORDER BY transaction_count DESC;

-- 8. Rank products within each category using a window function
SELECT
    category,
    product,
    product_revenue,
    DENSE_RANK() OVER (
        PARTITION BY category
        ORDER BY product_revenue DESC
    ) AS category_rank
FROM (
    SELECT category, product, SUM(revenue) AS product_revenue
    FROM sales
    GROUP BY category, product
) AS product_summary
ORDER BY category, category_rank;
