
USE olist_dw;

INSERT INTO fact_orders_items (
    order_id,
    order_item_id,
    customer_key,
    product_key,
    seller_key,
    purchase_date_key,
    customer_location_key,
    seller_location_key,
    order_status,
    shipping_limit_date,
    price,
    freight_value
)
SELECT
    oi.order_id,
    oi.order_item_id,

    c.customer_key,
    p.product_key,
    s.seller_key,

    d.date_key,

    cl.location_key,
    sl.location_key,

    o.order_status,
    oi.shipping_limit_date,

    oi.price,
    oi.freight_value

FROM staging_order_items oi

INNER JOIN staging_orders o
    ON oi.order_id = o.order_id

INNER JOIN dim_customers c
    ON o.customer_id = c.customer_id

INNER JOIN dim_products p
    ON oi.product_id = p.product_id

INNER JOIN dim_sellers s
    ON oi.seller_id = s.seller_id

INNER JOIN dim_date d
    ON DATE(o.order_purchase_timestamp) = d.full_date

INNER JOIN dim_location cl
    ON c.customer_zip_code_prefix = cl.zip_code_prefix
    AND c.customer_city = cl.city
    AND c.customer_state = cl.state
    AND cl.location_type = 'customer'

INNER JOIN dim_location sl
    ON s.seller_zip_code_prefix = sl.zip_code_prefix
    AND s.seller_city = sl.city
    AND s.seller_state = sl.state
    AND sl.location_type = 'seller';
