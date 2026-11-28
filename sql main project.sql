--CREATE Database ecommerce_analytics;
CREATE TABLE retail_sales (
    InvoiceNo VARCHAR(30),
    StockCode VARCHAR(30),
    Description TEXT,
    Quantity INTEGER,
    InvoiceDate TIMESTAMP,
    UnitPrice NUMERIC(12,2),
    CustomerID VARCHAR(30),
    Country VARCHAR(100),
    IsCancelled BOOLEAN,
    Revenue NUMERIC(14,2),
    Year INTEGER,
    Month INTEGER,
    MonthName VARCHAR(20),
    YearMonth VARCHAR(10)
);
SELECT * from retail_sales;
SELECT COUNT(*)
FROM retail_sales;

SELECT SUM(revenue)
FROM retail_sales;

SELECT COUNT(*)
FROM retail_sales
WHERE customerid IS NULL;
--Total revenue
SELECT
    ROUND(SUM(revenue), 2) AS total_revenue
FROM retail_sales;
--Total orders
SELECT
    COUNT(DISTINCT invoiceno) AS total_orders
FROM retail_sales;
--Total customers
SELECT
    COUNT(DISTINCT customerid) AS total_customers
FROM retail_sales;
--Total quantity sold
SELECT
    SUM(quantity) AS total_quantity
FROM retail_sales;
--Revenue by country
SELECT
    country,
    ROUND(SUM(revenue), 2) AS revenue
FROM retail_sales
GROUP BY country
ORDER BY revenue DESC;

--Top 10 revenue-generating products
SELECT
    stockcode,
    description,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY stockcode, description
ORDER BY total_revenue DESC
LIMIT 10;

--Monthly revenue
SELECT
    yearmonth,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM retail_sales
GROUP BY yearmonth
ORDER BY yearmonth;
--Average order value
SELECT
    ROUND(
        SUM(revenue) /
        NULLIF(COUNT(DISTINCT invoiceno), 0),
        2
    ) AS average_order_value
FROM retail_sales;
--Top 20 customers
SELECT
    customerid,
    ROUND(SUM(revenue), 2) AS total_spent
FROM retail_sales
WHERE customerid IS NOT NULL
GROUP BY customerid
ORDER BY total_spent DESC
LIMIT 20;
--Daily revenue
SELECT
    DATE(invoicedate) AS sales_date,
    SUM(revenue) AS daily_revenue
FROM retail_sales
GROUP BY DATE(invoicedate)
ORDER BY sales_date;
--Monthly revenue growth
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', invoicedate) AS month,
        SUM(revenue) AS revenue
    FROM retail_sales
    GROUP BY 1
),
growth AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_revenue
    FROM monthly_sales
)
SELECT
    month,
    revenue,
    previous_revenue,
    ROUND(
        100.0 * (revenue - previous_revenue) /
        NULLIF(previous_revenue, 0),
        2
    ) AS growth_percentage
FROM growth
ORDER BY month;
--Repeat customers
SELECT
    COUNT(*) AS repeat_customers
FROM (
    SELECT
        customerid
    FROM retail_sales
    WHERE customerid IS NOT NULL
    GROUP BY customerid
    HAVING COUNT(DISTINCT invoiceno) > 1
) AS customer_orders;

--Customer purchase frequency
SELECT
    customerid,
    COUNT(DISTINCT invoiceno) AS total_orders
FROM retail_sales
WHERE customerid IS NOT NULL
GROUP BY customerid
ORDER BY total_orders DESC;
--Revenue contribution by country
SELECT
    country,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(
        100.0 * SUM(revenue) /
        SUM(SUM(revenue)) OVER (),
        2
    ) AS revenue_percentage
FROM retail_sales
GROUP BY country
ORDER BY revenue DESC;
--Top 5 customers in each country
WITH customer_sales AS (
    SELECT
        country,
        customerid,
        SUM(revenue) AS revenue
    FROM retail_sales
    WHERE customerid IS NOT NULL
    GROUP BY country, customerid
),
ranked AS (
    SELECT *,
        DENSE_RANK() OVER (
            PARTITION BY country
            ORDER BY revenue DESC
        ) AS customer_rank
    FROM customer_sales
)
SELECT *
FROM ranked
WHERE customer_rank <= 5;






















