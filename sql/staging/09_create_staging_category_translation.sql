
USE olist_dw;

DROP TABLE IF EXISTS staging_category_translation;

CREATE TABLE staging_category_translation (
    product_category_name VARCHAR(100),
    product_category_name_english VARCHAR(100)
);

INSERT INTO staging_category_translation (
    product_category_name,
    product_category_name_english
)
SELECT
    TRIM(product_category_name),
    TRIM(product_category_name_english)
FROM raw_category_translation;
