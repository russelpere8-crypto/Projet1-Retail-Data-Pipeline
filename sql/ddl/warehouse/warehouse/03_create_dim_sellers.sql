
USE olist_dw;

-- Supprimer la table si elle existe
DROP TABLE IF EXISTS dim_sellers;

-- Créer la dimension vendeurs
CREATE TABLE dim_sellers (

    seller_key INT AUTO_INCREMENT PRIMARY KEY,

    seller_id VARCHAR(50) NOT NULL,
    seller_zip_code_prefix VARCHAR(10),
    seller_city VARCHAR(100),
    seller_state VARCHAR(2),

    CONSTRAINT uq_dim_sellers_seller_id
        UNIQUE (seller_id)

) ENGINE=InnoDB;

-- Charger les données depuis STAGING
INSERT INTO dim_sellers (
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
)
SELECT
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
FROM staging_sellers;
