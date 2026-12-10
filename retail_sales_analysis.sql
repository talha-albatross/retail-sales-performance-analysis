
-- =====================================================
-- PROJECT: RETAIL SALES PERFORMANCE ANALYSIS
-- TOOL: MySQL 8.0
-- DATASET: Sample Superstore
-- RECORDS: 9,994
-- =====================================================

USE retail_sales_analysis;

-- 1. DATA VALIDATION

-- Total records
SELECT COUNT(*) AS total_records
FROM superstore;

-- Total unique customers
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM superstore;

-- Total unique orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM superstore;

-- Check available categories
SELECT DISTINCT category
FROM superstore;

-- Check available regions
SELECT DISTINCT region
FROM superstore;

-- =====================================================
-- 2. KEY BUSINESS METRICS (KPIs)
-- =====================================================

-- Total Sales and Profit
SELECT
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM superstore;

-- Average Transaction Value (per row)
SELECT
    AVG(sales) AS average_transaction_value
FROM superstore;

-- Overall Profit Margin
SELECT
    ROUND(
        SUM(profit) / SUM(sales) * 100, 2
    ) AS profit_margin_percentage
FROM superstore;

-- Total Orders and Customers
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers
FROM superstore;
