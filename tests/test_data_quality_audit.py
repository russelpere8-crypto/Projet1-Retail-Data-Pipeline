
import pandas as pd

from data_quality_audit import audit_csv_file


def test_audit_csv_file_returns_correct_statistics(tmp_path):
    csv_file = tmp_path / "customers.csv"

    csv_file.write_text(
        "customer_id,city\n"
        "001,Paris\n"
        "002,Lyon\n"
        "002,Lyon\n"
        "003,\n",
        encoding="utf-8"
    )

    result = audit_csv_file(csv_file)

    assert result["file_name"] == "customers.csv"
    assert result["rows"] == 4
    assert result["columns"] == 2
    assert result["duplicates"] == 1
    assert result["missing_values"] == {"city": 1}
    assert result["data_types"]["customer_id"] == "int64"


def test_audit_csv_file_without_missing_values(tmp_path):
    csv_file = tmp_path / "customers.csv"

    csv_file.write_text(
        "customer_id,city\n"
        "001,Paris\n"
        "002,Lyon\n",
        encoding="utf-8"
    )

    result = audit_csv_file(csv_file)

    assert result["missing_values"] == {}
    assert result["duplicates"] == 0
