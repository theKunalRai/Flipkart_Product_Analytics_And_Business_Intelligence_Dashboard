
USE flipkart_analytics;

CREATE TABLE IF NOT EXISTS stg_flipkart_other_products (
    product_id BIGINT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    brand VARCHAR(100),
    retail_price DECIMAL(12,2),
    discount_price DECIMAL(12,2),
    discount_percentage DECIMAL(6,2),
    discount_amount DECIMAL(12,2),
    price_difference DECIMAL(12,2),
    rating DECIMAL(3,2),
    num_reviews BIGINT,
    seller_name VARCHAR(100),
    stock_status VARCHAR(30),
    rating_category VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS stg_category_catalog (
    product_id BIGINT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    brand VARCHAR(100),
    retail_price DECIMAL(12,2),
    discount_price DECIMAL(12,2),
    discount_percentage DECIMAL(6,2),
    discount_amount DECIMAL(12,2),
    rating DECIMAL(3,2),
    review_count BIGINT,
    product_url TEXT
);

CREATE TABLE IF NOT EXISTS stg_seller_performance (
    product_id BIGINT PRIMARY KEY,
    product_name VARCHAR(100),
    rating DECIMAL(3,2),
    review_count BIGINT,
    stock_status VARCHAR(30),
    rating_category VARCHAR(30),
    seller_name VARCHAR(100)
);
