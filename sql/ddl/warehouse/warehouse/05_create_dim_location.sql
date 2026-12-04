
USE olist_dw;

DROP TABLE IF EXISTS dim_location;

CREATE TABLE dim_location (

    location_key INT AUTO_INCREMENT PRIMARY KEY,

    zip_code_prefix VARCHAR(10),
    city VARCHAR(100),
    state VARCHAR(2),
    location_type VARCHAR(20) NOT NULL

) ENGINE=InnoDB;

