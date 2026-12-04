
from pathlib import Path

from database.run_sql import execute_sql_file


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DIMENSION_SCRIPTS = [
    "01_create_dim_customers.sql",
    "02_create_dim_products.sql",
    "03_create_dim_sellers.sql",
    "04_create_dim_date.sql",
    "05_create_dim_location.sql",
]


def run_one_dimension(index: int):
    if index < 1 or index > len(DIMENSION_SCRIPTS):
        raise ValueError("Dimension number must be between 1 and 5.")

    script_name = DIMENSION_SCRIPTS[index - 1]

    script_path = (
        PROJECT_ROOT
        / "sql"
        / "ddl"
        / "warehouse"
        / "warehouse"
        / script_name
    )

    confirmation = input(
        f"This will DROP and recreate the dimension from {script_name}. "
        "Type REBUILD to continue: "
    )

    if confirmation != "REBUILD":
        print("Operation cancelled.")
        return

    execute_sql_file(script_path)
    print(f"Dimension {index} completed: {script_name}")
