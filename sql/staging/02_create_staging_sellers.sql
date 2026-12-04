USE olist_dw;

DROP TABLE IF EXISTS staging_sellers;

CREATE TABLE staging_sellers (
    seller_id VARCHAR(50),
    seller_zip_code_prefix VARCHAR(10),
    seller_city VARCHAR(100),
    seller_state VARCHAR(2)
);

INSERT INTO staging_sellers (
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
)
SELECT
    TRIM(seller_id),
    TRIM(seller_zip_code_prefix),
    TRIM(seller_city),
    UPPER(TRIM(seller_state))
FROM raw_sellers;