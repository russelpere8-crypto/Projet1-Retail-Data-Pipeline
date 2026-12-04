
from pathlib import Path
import pandas as pd


def audit_csv_file(file_path):
    df = pd.read_csv(file_path)

    missing_values = df.isnull().sum()
    columns_with_missing = missing_values[missing_values > 0]

    return {
        "file_name": Path(file_path).name,
        "rows": len(df),
        "columns": len(df.columns),
        "duplicates": int(df.duplicated().sum()),
        "missing_values": columns_with_missing.to_dict(),
        "data_types": df.dtypes.astype(str).to_dict()
    }


def run_data_quality_audit(raw_data_dir):

    raw_data_dir = Path(raw_data_dir)
    csv_files = sorted(raw_data_dir.glob("*.csv"))

    print("AUDIT DE QUALITÉ DES DONNÉES OLIST")

    for file_path in csv_files:

        result = audit_csv_file(file_path)

        print(f"\nTABLE : {result['file_name']}")

        print(f"Nombre de lignes : {result['rows']}")
        print(f"Nombre de colonnes : {result['columns']}")
        print(
            "Nombre de lignes entièrement dupliquées : "
            f"{result['duplicates']}"
        )

        if not result["missing_values"]:
            print("Valeurs manquantes : aucune")
        else:
            print("Valeurs manquantes :")

            for column, count in result["missing_values"].items():
                percentage = (count / result["rows"]) * 100
                print(
                    f"  - {column} : {count} "
                    f"({percentage:.2f}%)"
                )

        print("\nTypes de données :")
        for column, data_type in result["data_types"].items():
            print(f"  - {column} : {data_type}")

    print("AUDIT TERMINÉ")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_data_dir = project_root / "data" / "raw"

    run_data_quality_audit(raw_data_dir)
