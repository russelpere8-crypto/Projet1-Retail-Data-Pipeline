USE olist_dw;

DROP TABLE IF EXISTS staging_order_items;

CREATE TABLE staging_order_items (
    order_id VARCHAR(50),
    order_item_id INT,
    product_id VARCHAR(50),
    seller_id VARCHAR(50),
    shipping_limit_date DATETIME,
    price DECIMAL(10,2),
    freight_value DECIMAL(10,2)
);

INSERT INTO staging_order_items (
    order_id,
    order_item_id,
    product_id,
    seller_id,
    shipping_limit_date,
    price,
    freight_value
)
SELECT
    TRIM(order_id),
    CAST(TRIM(order_item_id) AS UNSIGNED),
    TRIM(product_id),
    TRIM(seller_id),
    STR_TO_DATE(
        TRIM(shipping_limit_date),
        '%Y-%m-%d %H:%i:%s'
    ),
    CAST(TRIM(price) AS DECIMAL(10,2)),
    CAST(TRIM(freight_value) AS DECIMAL(10,2))
FROM raw_order_items;