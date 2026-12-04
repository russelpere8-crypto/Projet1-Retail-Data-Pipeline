USE olist_dw;

DROP TABLE IF EXISTS staging_customers;

CREATE TABLE staging_customers (
    customer_id VARCHAR(50),
    customer_unique_id VARCHAR(50),
    customer_zip_code_prefix VARCHAR(10),
    customer_city VARCHAR(100),
    customer_state VARCHAR(2)
);

INSERT INTO staging_customers (
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
)
SELECT
    TRIM(customer_id),
    TRIM(customer_unique_id),
    TRIM(customer_zip_code_prefix),
    TRIM(customer_city),
    UPPER(TRIM(customer_state))
FROM raw_customers;