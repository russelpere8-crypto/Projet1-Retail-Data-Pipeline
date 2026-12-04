
USE olist_dw;

DROP TABLE IF EXISTS dim_products;

CREATE TABLE dim_products (

    product_key INT AUTO_INCREMENT PRIMARY KEY,

    product_id VARCHAR(50) NOT NULL,

    product_category_name VARCHAR(100),
    product_category_name_english VARCHAR(100),

    product_name_length INT,
    product_description_length INT,
    product_photos_qty INT,

    product_weight_g INT,
    product_length_cm INT,
    product_height_cm INT,
    product_width_cm INT,

    CONSTRAINT uq_dim_products_product_id
        UNIQUE (product_id)

) ENGINE=InnoDB;

INSERT INTO dim_products (
    product_id,
    product_category_name,
    product_category_name_english,
    product_name_length,
    product_description_length,
    product_photos_qty,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
)
SELECT
    p.product_id,
    p.product_category_name,
    ct.product_category_name_english,
    p.product_name_length,
    p.product_description_length,
    p.product_photos_qty,
    p.product_weight_g,
    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm
FROM staging_products p
LEFT JOIN staging_category_translation ct
    ON p.product_category_name = ct.product_category_name;
