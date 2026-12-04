USE olist_dw;

DROP TABLE IF EXISTS staging_order_payments;

CREATE TABLE staging_order_payments (
    order_id VARCHAR(50),
    payment_sequential INT,
    payment_type VARCHAR(50),
    payment_installments INT,
    payment_value DECIMAL(10,2)
);

INSERT INTO staging_order_payments (
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value
)
SELECT
    TRIM(order_id),
    CAST(TRIM(payment_sequential) AS UNSIGNED),
    LOWER(TRIM(payment_type)),
    CAST(TRIM(payment_installments) AS UNSIGNED),
    CAST(TRIM(payment_value) AS DECIMAL(10,2))
FROM raw_order_payments;