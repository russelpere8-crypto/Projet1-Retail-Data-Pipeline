USE olist_dw;

DROP TABLE IF EXISTS staging_order_reviews;

CREATE TABLE staging_order_reviews (
    review_id VARCHAR(50),
    order_id VARCHAR(50),
    review_score INT,
    review_comment_title TEXT,
    review_comment_message TEXT,
    review_creation_date DATETIME,
    review_answer_timestamp DATETIME
);

INSERT INTO staging_order_reviews (
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
)
SELECT
    TRIM(review_id),
    TRIM(order_id),
    CAST(TRIM(review_score) AS UNSIGNED),
    NULLIF(TRIM(review_comment_title), ''),
    NULLIF(TRIM(review_comment_message), ''),
    STR_TO_DATE(
        NULLIF(TRIM(review_creation_date), ''),
        '%Y-%m-%d %H:%i:%s'
    ),
    STR_TO_DATE(
        NULLIF(TRIM(review_answer_timestamp), ''),
        '%Y-%m-%d %H:%i:%s'
    )
FROM raw_order_reviews;