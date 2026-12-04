
USE olist_dw;

DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date (

    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL,

    day INT NOT NULL,
    month INT NOT NULL,
    month_name VARCHAR(20) NOT NULL,

    quarter INT NOT NULL,
    year INT NOT NULL,

    day_of_week INT NOT NULL,
    day_name VARCHAR(20) NOT NULL,

    is_weekend BOOLEAN NOT NULL

) ENGINE=InnoDB;

INSERT INTO dim_date (
    date_key,
    full_date,
    day,
    month,
    month_name,
    quarter,
    year,
    day_of_week,
    day_name,
    is_weekend
)
SELECT DISTINCT
    CAST(DATE_FORMAT(d.calendar_date, '%Y%m%d') AS UNSIGNED),
    d.calendar_date,
    DAY(d.calendar_date),
    MONTH(d.calendar_date),
    MONTHNAME(d.calendar_date),
    QUARTER(d.calendar_date),
    YEAR(d.calendar_date),
    DAYOFWEEK(d.calendar_date),
    DAYNAME(d.calendar_date),
    CASE
        WHEN DAYOFWEEK(d.calendar_date) IN (1, 7)
        THEN TRUE
        ELSE FALSE
    END
FROM (
    SELECT DATE(order_purchase_timestamp) AS calendar_date
    FROM staging_orders
    WHERE order_purchase_timestamp IS NOT NULL

    UNION

    SELECT DATE(order_approved_at)
    FROM staging_orders
    WHERE order_approved_at IS NOT NULL

    UNION

    SELECT DATE(order_delivered_carrier_date)
    FROM staging_orders
    WHERE order_delivered_carrier_date IS NOT NULL

    UNION

    SELECT DATE(order_delivered_customer_date)
    FROM staging_orders
    WHERE order_delivered_customer_date IS NOT NULL

    UNION

    SELECT DATE(order_estimated_delivery_date)
    FROM staging_orders
    WHERE order_estimated_delivery_date IS NOT NULL
) AS d;
