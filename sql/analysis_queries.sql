-- Q1 - Overall business KPIs
SELECT COUNT(DISTINCT order_id) AS total_orders,
       COUNT(DISTINCT customer_id) AS total_customers,
       ROUND(SUM(sales),2) AS total_sales,
       ROUND(AVG(sales),2) AS avg_sales_per_line,
       ROUND(SUM(sales)/COUNT(DISTINCT order_id),2) AS avg_order_value
FROM sales;

-- Q2 - Sales and share by category
SELECT category,
       ROUND(SUM(sales),2) AS total_sales,
       ROUND(100*SUM(sales)/(SELECT SUM(sales) FROM sales),2) AS pct_share
FROM sales
GROUP BY category
ORDER BY total_sales DESC;

-- Q3 - Yearly sales with year over year growth
WITH y AS (
    SELECT order_year, SUM(sales) AS total_sales
    FROM sales GROUP BY order_year
)
SELECT order_year,
       ROUND(total_sales,2) AS total_sales,
       ROUND(100*(total_sales - LAG(total_sales) OVER (ORDER BY order_year))
             / LAG(total_sales) OVER (ORDER BY order_year),2) AS yoy_growth_pct
FROM y
ORDER BY order_year;

-- Q4 - Top 10 customers by sales
SELECT customer_name, segment,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(sales),2) AS total_sales
FROM sales
GROUP BY customer_name, segment
ORDER BY total_sales DESC
LIMIT 10;

-- Q5 - Sales by region and segment
SELECT region, segment, ROUND(SUM(sales),2) AS total_sales
FROM sales
GROUP BY region, segment
ORDER BY region, total_sales DESC;

-- Q6 - Top 3 sub-categories inside each category using RANK
WITH s AS (
    SELECT category, sub_category, SUM(sales) AS total_sales
    FROM sales GROUP BY category, sub_category
), r AS (
    SELECT category, sub_category, total_sales,
           RANK() OVER (PARTITION BY category ORDER BY total_sales DESC) AS rnk
    FROM s
)
SELECT category, sub_category, ROUND(total_sales,2) AS total_sales, rnk
FROM r
WHERE rnk <= 3
ORDER BY category, rnk;

-- Q7 - Monthly sales trend
SELECT order_year, order_month, month_name,
       ROUND(SUM(sales),2) AS total_sales
FROM sales
GROUP BY order_year, order_month, month_name
ORDER BY order_year, order_month;

-- Q8 - Ship mode performance
SELECT ship_mode,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(AVG(ship_days),2) AS avg_ship_days,
       ROUND(SUM(sales),2) AS total_sales
FROM sales
GROUP BY ship_mode
ORDER BY avg_ship_days;

-- Q9 - Customer value groups using CASE WHEN
SELECT value_group, COUNT(*) AS customers, ROUND(SUM(cust_sales),2) AS group_sales
FROM (
    SELECT customer_id, SUM(sales) AS cust_sales,
           CASE WHEN SUM(sales) >= 5000 THEN 'High Value'
                WHEN SUM(sales) >= 1000 THEN 'Medium Value'
                ELSE 'Low Value' END AS value_group
    FROM sales GROUP BY customer_id
) t
GROUP BY value_group
ORDER BY group_sales DESC;

-- Q10 - States with sales above the average state using HAVING
SELECT state, ROUND(SUM(sales),2) AS total_sales
FROM sales
GROUP BY state
HAVING SUM(sales) > (
    SELECT AVG(st) FROM (SELECT SUM(sales) AS st FROM sales GROUP BY state) x
)
ORDER BY total_sales DESC;