
CREATE TABLE fact_orders_items (
    fact_key BIGINT NOT NULL AUTO_INCREMENT,
    order_id VARCHAR(50) NOT NULL,
    order_item_id INT NOT NULL,
    customer_key INT NOT NULL,
    product_key INT NOT NULL,
    seller_key INT NOT NULL,
    purchase_date_key INT NOT NULL,
    customer_location_key INT NOT NULL,
    seller_location_key INT NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    shipping_limit_date DATETIME DEFAULT NULL,
    price DECIMAL(10,2) NOT NULL,
    freight_value DECIMAL(10,2) NOT NULL,

    PRIMARY KEY (fact_key),

    UNIQUE KEY uq_fact_order_item (order_id, order_item_id),

    KEY fk_fact_customer (customer_key),
    KEY fk_fact_product (product_key),
    KEY fk_fact_seller (seller_key),
    KEY fk_fact_purchase_date (purchase_date_key),
    KEY fk_fact_customer_location (customer_location_key),
    KEY fk_fact_seller_location (seller_location_key),

    CONSTRAINT fk_fact_customer
        FOREIGN KEY (customer_key)
        REFERENCES dim_customers(customer_key),

    CONSTRAINT fk_fact_customer_location
        FOREIGN KEY (customer_location_key)
        REFERENCES dim_location(location_key),

    CONSTRAINT fk_fact_product
        FOREIGN KEY (product_key)
        REFERENCES dim_products(product_key),

    CONSTRAINT fk_fact_purchase_date
        FOREIGN KEY (purchase_date_key)
        REFERENCES dim_date(date_key),

    CONSTRAINT fk_fact_seller
        FOREIGN KEY (seller_key)
        REFERENCES dim_sellers(seller_key),

    CONSTRAINT fk_fact_seller_location
        FOREIGN KEY (seller_location_key)
        REFERENCES dim_location(location_key)

) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_unicode_ci;
