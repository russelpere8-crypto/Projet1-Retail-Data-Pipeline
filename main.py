import argparse

from src.database.run_sql import run_staging
from database.connection import get_connection


REQUIRED_TABLES = [

    "raw_customers",
    "raw_geolocation",
    "raw_order_items",
    "raw_order_payments",
    "raw_order_reviews",
    "raw_orders",
    "raw_products",
    "raw_sellers",
    "raw_category_translation",


    "staging_customers",
    "staging_sellers",
    "staging_products",
    "staging_orders",
    "staging_order_items",
    "staging_order_payments",
    "staging_order_reviews",
    "staging_geolocation",
    "staging_category_translation",


    "dim_customers",
    "dim_products",
    "dim_sellers",
    "dim_date",
    "dim_location",
    "fact_orders_items",
]


def main():
    parser = argparse.ArgumentParser(
        description="Olist Retail Data Pipeline"
    )

    parser.add_argument(
        "--refresh-staging",
        action="store_true",
        help="Recreate and reload all STAGING tables"
    )

    args = parser.parse_args()

    if args.refresh_staging:
        confirmation = input(
            "WARNING: This will DROP and recreate STAGING tables. "
            "Continue? (yes/no): "
        )

        if confirmation.lower() != "yes":
            print("STAGING refresh cancelled.")
            return

        run_staging()

    run_database_audit()


if __name__ == "__main__":
    main()
