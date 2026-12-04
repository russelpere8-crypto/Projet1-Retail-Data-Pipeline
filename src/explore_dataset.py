
from pathlib import Path
import csv


project_root = Path(__file__).resolve().parent.parent

raw_data_dir = project_root / "data" / "raw"

csv_files = sorted(raw_data_dir.glob("*.csv"))

print(f"Nombre de fichiers CSV : {len(csv_files)}")


for file in csv_files:

    print(f"\nFichier : {file.name}")

    with open(file, "r", encoding="utf-8-sig", newline="") as f:

        reader = csv.reader(f)

        headers = next(reader, [])

        row_count = sum(1 for row in reader)

    print(f"Nombre de lignes : {row_count}")
    print(f"Nombre de colonnes : {len(headers)}")
    print(f"Colonnes : {headers}")

