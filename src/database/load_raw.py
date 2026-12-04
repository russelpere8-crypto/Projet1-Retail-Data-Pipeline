
from pathlib import Path

import pandas as pd

from ingestion.extract import get_raw_files
from database.connection import get_connection


TABLE_MAPPING = {
    "olist_customers_dataset.csv": "raw_customers",
    "olist_geolocation_dataset.csv": "raw_geolocation",
    "olist_order_items_dataset.csv": "raw_order_items",
    "olist_order_payments_dataset.csv": "raw_order_payments",
    "olist_order_reviews_dataset.csv": "raw_order_reviews",
    "olist_orders_dataset.csv": "raw_orders",
    "olist_products_dataset.csv": "raw_products",
    "olist_sellers_dataset.csv": "raw_sellers",
    "product_category_name_translation.csv": "raw_category_translation",
}


def check_raw_tables_empty(cursor):

    for table_name in TABLE_MAPPING.values():
        cursor.execute(
            f"SELECT 1 FROM `{table_name}` LIMIT 1"
        )

        if cursor.fetchone() is not None:
            raise RuntimeError(
                f"RAW table '{table_name}' already contains data. "
                "Loading cancelled to prevent duplicates."
            )


def prepare_dataframe(df: pd.DataFrame) -> list:

    df = df.astype(object).where(pd.notna(df), None)

    return list(df.itertuples(index=False, name=None))


def insert_dataframe(
    df: pd.DataFrame,
    table_name: str,
    cursor
) -> int:

    if df.empty:
        return 0

    columns = list(df.columns)

    column_names = ", ".join(
        f"`{column}`" for column in columns
    )

    placeholders = ", ".join(["%s"] * len(columns))

    query = (
        f"INSERT INTO `{table_name}` "
        f"({column_names}) VALUES ({placeholders})"
    )

    rows = prepare_dataframe(df)

    cursor.executemany(query, rows)

    return len(rows)


def load_csv_to_mysql(
    file_path: Path,
    table_name: str,
    cursor,
    chunksize: int = 10_000
) -> int:

    total_inserted = 0

    for chunk in pd.read_csv(
        file_path,
        chunksize=chunksize,
        dtype=str,
        keep_default_na=False,
        na_values=[""]
    ):
        inserted = insert_dataframe(
            chunk,
            table_name,
            cursor
        )

        total_inserted += inserted

    return total_inserted


def load_all_raw_data():

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        check_raw_tables_empty(cursor)

        files = get_raw_files()
        total_rows = 0

        for file_path in files:
            table_name = TABLE_MAPPING.get(file_path.name)

            if table_name is None:
                raise ValueError(
                    f"No table mapping found for {file_path.name}"
                )

            print(f"Loading {file_path.name} into {table_name}...")

            inserted_rows = load_csv_to_mysql(
                file_path,
                table_name,
                cursor
            )

            total_rows += inserted_rows

            print(f"Inserted: {inserted_rows} rows")

        connection.commit()

        print("=" * 60)
        print("RAW DATA LOADING SUCCESSFUL!")
        print(f"Total rows inserted: {total_rows}")

    except Exception as error:
        connection.rollback()

        print("RAW DATA LOADING FAILED!")
        print(f"Error: {error}")

        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
