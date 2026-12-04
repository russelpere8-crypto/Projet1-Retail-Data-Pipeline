USE olist_dw;

DROP TABLE IF EXISTS staging_products;

CREATE TABLE staging_products (
    product_id VARCHAR(50),
    product_category_name VARCHAR(100),
    product_name_length INT,
    product_description_length INT,
    product_photos_qty INT,
    product_weight_g INT,
    product_length_cm INT,
    product_height_cm INT,
    product_width_cm INT
);

INSERT INTO staging_products (
    product_id,
    product_category_name,
    product_name_length,
    product_description_length,
    product_photos_qty,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
)
SELECT
    TRIM(product_id),
    NULLIF(TRIM(product_category_name), ''),
    CAST(NULLIF(TRIM(product_name_lenght), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_description_lenght), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_photos_qty), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_weight_g), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_length_cm), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_height_cm), '') AS UNSIGNED),
    CAST(NULLIF(TRIM(product_width_cm), '') AS UNSIGNED)
FROM raw_products;