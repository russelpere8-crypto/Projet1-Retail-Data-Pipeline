
from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

raw_data_dir = project_root / "data" / "raw"

files_to_preview = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_customers_dataset.csv",
]

for file_name in files_to_preview:

    file_path = raw_data_dir / file_name

    df = pd.read_csv(file_path)

    print(f"FICHIER : {file_name}")

    print(df.head())

    print("\nTypes de données :")
    print(df.dtypes)
