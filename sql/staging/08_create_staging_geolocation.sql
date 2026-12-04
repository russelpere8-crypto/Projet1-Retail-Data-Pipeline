USE olist_dw;

DROP TABLE IF EXISTS staging_geolocation;

CREATE TABLE staging_geolocation (
    geolocation_zip_code_prefix VARCHAR(10),
    geolocation_lat DECIMAL(11,8),
    geolocation_lng DECIMAL(11,8),
    geolocation_city VARCHAR(100),
    geolocation_state VARCHAR(2)
);

INSERT INTO staging_geolocation (
    geolocation_zip_code_prefix,
    geolocation_lat,
    geolocation_lng,
    geolocation_city,
    geolocation_state
)
SELECT
    TRIM(zip_code),
    CAST(TRIM(latitude) AS DECIMAL(11,8)),
    CAST(TRIM(longitude) AS DECIMAL(11,8)),
    TRIM(city),
    UPPER(TRIM(state))
FROM (
    SELECT DISTINCT
        BINARY geolocation_zip_code_prefix AS zip_code,
        BINARY geolocation_lat AS latitude,
        BINARY geolocation_lng AS longitude,
        BINARY geolocation_city AS city,
        BINARY geolocation_state AS state
    FROM raw_geolocation
) AS unique_geolocation;
