
from database.connection import get_connection


BATCH_SIZE = 500


SELECT_FACT_BATCH = """
SELECT
    oi.order_id,
    oi.order_item_id,
    c.customer_key,
    p.product_key,
    s.seller_key,
    d.date_key,
    cl.location_key,
    sl.location_key,
    o.order_status,
    oi.shipping_limit_date,
    oi.price,
    oi.freight_value

FROM staging_order_items oi

INNER JOIN staging_orders o
    ON oi.order_id = o.order_id

INNER JOIN dim_customers c
    ON o.customer_id = c.customer_id

INNER JOIN dim_products p
    ON oi.product_id = p.product_id

INNER JOIN dim_sellers s
    ON oi.seller_id = s.seller_id

INNER JOIN dim_date d
    ON DATE(o.order_purchase_timestamp) = d.full_date

INNER JOIN dim_location cl
    ON c.customer_zip_code_prefix = cl.zip_code_prefix
    AND c.customer_city = cl.city
    AND c.customer_state = cl.state
    AND cl.location_type = 'customer'

INNER JOIN dim_location sl
    ON s.seller_zip_code_prefix = sl.zip_code_prefix
    AND s.seller_city = sl.city
    AND s.seller_state = sl.state
    AND sl.location_type = 'seller'

WHERE (oi.order_id, oi.order_item_id) > (%s, %s)

ORDER BY oi.order_id, oi.order_item_id
LIMIT 500
"""


INSERT_FACT_BATCH = """
INSERT INTO fact_orders_items (
    order_id,
    order_item_id,
    customer_key,
    product_key,
    seller_key,
    purchase_date_key,
    customer_location_key,
    seller_location_key,
    order_status,
    shipping_limit_date,
    price,
    freight_value
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""


def load_fact_orders_items():
    connection = get_connection()
    cursor = None

    last_order_id = ""
    last_order_item_id = 0
    total_inserted = 0

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM fact_orders_items"
        )

        existing_rows = cursor.fetchone()[0]

        if existing_rows > 0:
            raise RuntimeError(
                "Fact table is not empty. Loading cancelled."
            )

        while True:
            cursor.execute(
                SELECT_FACT_BATCH,
                (last_order_id, last_order_item_id)
            )

            rows = cursor.fetchall()

            if not rows:
                break

            cursor.executemany(INSERT_FACT_BATCH, rows)
            connection.commit()

            last_order_id = rows[-1][0]
            last_order_item_id = rows[-1][1]

            total_inserted += len(rows)

            print(
                f"Inserted: {total_inserted:,} rows"
            )

        print("FACT TABLE LOADING COMPLETED")
        print(f"Total inserted: {total_inserted:,}")

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
if __name__ == "__main__":
    confirmation = input(
        "Type LOAD to start fact table loading: "
    )

    if confirmation == "LOAD":
        load_fact_orders_items()
    else:
        print("Loading cancelled.")