CREATE DATABASE IF NOT EXISTS superstore_db;
USE superstore_db;

DROP TABLE IF EXISTS sales;
CREATE TABLE sales (
    row_id        INT PRIMARY KEY,
    order_id      VARCHAR(20),
    order_date    DATE,
    ship_date     DATE,
    ship_mode     VARCHAR(30),
    customer_id   VARCHAR(15),
    customer_name VARCHAR(60),
    segment       VARCHAR(20),
    country       VARCHAR(30),
    city          VARCHAR(50),
    state         VARCHAR(40),
    postal_code   VARCHAR(10),
    region        VARCHAR(15),
    product_id    VARCHAR(20),
    category      VARCHAR(20),
    sub_category  VARCHAR(20),
    product_name  VARCHAR(255),
    sales         DECIMAL(12,4),
    order_year    INT,
    order_month   INT,
    month_name    VARCHAR(12),
    order_quarter INT,
    ship_days     INT
);