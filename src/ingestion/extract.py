
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

import pandas as pd
def get_raw_files():

    if not RAW_DATA_DIR.exists():
        raise FileNotFoundError(
            f"Le dossier des données brutes est introuvable : {RAW_DATA_DIR}"
        )

    csv_files = sorted(RAW_DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("Aucun fichier CSV trouvé dans le dossier raw.")

    return csv_files


def extract_csv(file_path: Path) -> pd.DataFrame:

    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".csv":
        raise ValueError("The file must be a CSV file.")

    df = pd.read_csv(file_path)

    return df
