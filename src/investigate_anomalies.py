
from pathlib import Path
import pandas as pd


project_root = Path(__file__).resolve().parent.parent
raw_data_dir = project_root / "data" / "raw"

orders_path = raw_data_dir / "olist_orders_dataset.csv"
products_path = raw_data_dir / "olist_products_dataset.csv"

orders = pd.read_csv(orders_path)
products = pd.read_csv(products_path)

print("INVESTIGATION : ORDERS")

print("\nNombre de commandes par statut :")

status_counts = orders["order_status"].value_counts()

print(status_counts)

date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
]


for column in date_columns:
    orders[f"{column}_missing"] = orders[column].isnull()


print("\nDates manquantes par statut :")

missing_by_status = orders.groupby("order_status")[[
    "order_approved_at_missing",
    "order_delivered_carrier_date_missing",
    "order_delivered_customer_date_missing",
]].sum()

print(missing_by_status)


print("INVESTIGATION : PRODUCTS")


descriptive_columns = [
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
]

missing_masks = products[descriptive_columns].isnull()

print("\nNombre de valeurs manquantes par colonne :")
print(missing_masks.sum())

all_four_missing = missing_masks.all(axis=1).sum()

print(
    "\nProduits où les 4 colonnes sont manquantes :",
    all_four_missing
)

at_least_one_missing = missing_masks.any(axis=1).sum()

print(
    "Produits où au moins une colonne est manquante :",
    at_least_one_missing
)

partial_missing = at_least_one_missing - all_four_missing

print(
    "Produits avec des données partiellement manquantes :",
    partial_missing
)


physical_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
]

print("\nValeurs manquantes dans les caractéristiques physiques :")
print(products[physical_columns].isnull().sum())

physical_missing_masks = products[physical_columns].isnull()

all_physical_missing = physical_missing_masks.all(axis=1).sum()
at_least_one_physical_missing = physical_missing_masks.any(axis=1).sum()

print(
    "\nProduits où les 4 caractéristiques physiques sont manquantes :",
    all_physical_missing
)

print(
    "Produits avec au moins une caractéristique physique manquante :",
    at_least_one_physical_missing
)

print(
    "Produits avec des caractéristiques partiellement manquantes :",
    at_least_one_physical_missing - all_physical_missing
)

print("\nINVESTIGATION TERMINEE")
