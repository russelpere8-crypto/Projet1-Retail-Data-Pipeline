
from pathlib import Path

import pandas as pd
import pytest

from src.ingestion.extract import get_raw_files, extract_csv


def test_get_raw_files_returns_csv_files(tmp_path, monkeypatch):

    (tmp_path / "customers.csv").touch()
    (tmp_path / "orders.csv").touch()
    (tmp_path / "readme.txt").touch()

    monkeypatch.setattr(
        "src.ingestion.extract.RAW_DATA_DIR",
        tmp_path
    )

    result = get_raw_files()

    assert len(result) == 2
    assert [file.name for file in result] == [
        "customers.csv",
        "orders.csv"
    ]


def test_get_raw_files_raises_error_if_directory_missing(
    tmp_path, monkeypatch
):
    missing_directory = tmp_path / "missing"

    monkeypatch.setattr(
        "src.ingestion.extract.RAW_DATA_DIR",
        missing_directory
    )

    with pytest.raises(FileNotFoundError):
        get_raw_files()


def test_get_raw_files_raises_error_if_no_csv(
    tmp_path, monkeypatch
):
    (tmp_path / "readme.txt").touch()

    monkeypatch.setattr(
        "src.ingestion.extract.RAW_DATA_DIR",
        tmp_path
    )

    with pytest.raises(FileNotFoundError):
        get_raw_files()


def test_extract_csv_returns_dataframe(tmp_path):
    csv_file = tmp_path / "customers.csv"

    csv_file.write_text(
        "customer_id,city\n"
        "001,Paris\n"
        "002,Lyon\n",
        encoding="utf-8"
    )

    result = extract_csv(csv_file)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert list(result.columns) == ["customer_id", "city"]


def test_extract_csv_raises_error_if_file_missing(tmp_path):
    missing_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        extract_csv(missing_file)


def test_extract_csv_raises_error_if_file_is_not_csv(tmp_path):
    text_file = tmp_path / "data.txt"
    text_file.write_text("some data", encoding="utf-8")

    with pytest.raises(ValueError):
        extract_csv(text_file)

