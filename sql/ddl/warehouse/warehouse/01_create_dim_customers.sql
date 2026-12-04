
USE olist_dw;

-- 1. Supprimer la table si elle existe déjà
DROP TABLE IF EXISTS dim_customers;

-- 2. Créer la dimension clients
CREATE TABLE dim_customers (

    customer_key INT AUTO_INCREMENT PRIMARY KEY,

    customer_id VARCHAR(50) NOT NULL,
    customer_unique_id VARCHAR(50) NOT NULL,

    customer_zip_code_prefix VARCHAR(10),
    customer_city VARCHAR(100),
    customer_state VARCHAR(2),

    CONSTRAINT uq_dim_customers_customer_id
        UNIQUE (customer_id)

) ENGINE=InnoDB;

-- 3. Charger les données depuis STAGING
INSERT INTO dim_customers (
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
)
SELECT
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
FROM staging_customers;
