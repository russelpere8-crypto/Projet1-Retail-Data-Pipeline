
import database.load_raw as load_raw
import pandas as pd
import pytest

from database.load_raw import (
    prepare_dataframe,
    insert_dataframe,
    load_csv_to_mysql
)


def test_prepare_dataframe_converts_missing_values():
    df = pd.DataFrame({
        "customer_id": ["001", "002"],
        "city": ["Paris", None]
    })

    result = prepare_dataframe(df)

    assert result == [
        ("001", "Paris"),
        ("002", None)
    ]


def test_insert_dataframe_inserts_rows():
    df = pd.DataFrame({
        "customer_id": ["001", "002"],
        "city": ["Paris", "Lyon"]
    })

    class FakeCursor:
        def __init__(self):
            self.query = None
            self.rows = None

        def executemany(self, query, rows):
            self.query = query
            self.rows = list(rows)

    cursor = FakeCursor()

    result = insert_dataframe(
        df,
        "raw_customers",
        cursor
    )

    assert result == 2
    assert len(cursor.rows) == 2
    assert "INSERT INTO `raw_customers`" in cursor.query


def test_insert_dataframe_returns_zero_if_empty():
    df = pd.DataFrame(columns=["customer_id", "city"])

    class FakeCursor:
        def executemany(self, query, rows):
            pytest.fail("executemany ne devrait pas être appelé")

    cursor = FakeCursor()

    result = insert_dataframe(
        df,
        "raw_customers",
        cursor
    )

    assert result == 0


def test_load_csv_to_mysql_returns_total_inserted_rows(tmp_path):
    csv_file = tmp_path / "customers.csv"

    csv_file.write_text(
        "customer_id,city\n"
        "001,Paris\n"
        "002,Lyon\n"
        "003,Marseille\n",
        encoding="utf-8"
    )

    class FakeCursor:
        def __init__(self):
            self.inserted_rows = 0
            self.batches = []

        def executemany(self, query, rows):
            rows = list(rows)
            self.inserted_rows += len(rows)
            self.batches.append(len(rows))

    cursor = FakeCursor()

    result = load_csv_to_mysql(
        csv_file,
        "raw_customers",
        cursor,
        chunksize=2
    )

    assert result == 3
    assert cursor.inserted_rows == 3
    assert cursor.batches == [2, 1]


def test_load_all_raw_data_success(monkeypatch, tmp_path):
    csv_file = tmp_path / "olist_customers_dataset.csv"
    csv_file.touch()

    class FakeCursor:
        def __init__(self):
            self.closed = False

        def execute(self, query):
            pass

        def fetchone(self):
            return None

        def close(self):
            self.closed = True

    class FakeConnection:
        def __init__(self):
            self.fake_cursor = FakeCursor()
            self.committed = False
            self.closed = False

        def cursor(self):
            return self.fake_cursor

        def commit(self):
            self.committed = True

        def rollback(self):
            pass

        def close(self):
            self.closed = True

    fake_connection = FakeConnection()

    monkeypatch.setattr(
        load_raw,
        "get_connection",
        lambda: fake_connection
    )

    monkeypatch.setattr(
        load_raw,
        "get_raw_files",
        lambda: [csv_file]
    )

    monkeypatch.setattr(
        load_raw,
        "load_csv_to_mysql",
        lambda *args, **kwargs: 5
    )

    load_raw.load_all_raw_data()

    assert fake_connection.committed is True
    assert fake_connection.closed is True
    assert fake_connection.fake_cursor.closed is True


def test_load_all_raw_data_rolls_back_on_error(monkeypatch, tmp_path):
    unknown_file = tmp_path / "unknown_file.csv"
    unknown_file.touch()

    class FakeCursor:
        def __init__(self):
            self.closed = False

        def execute(self, query):
            pass

        def fetchone(self):
            return None

        def close(self):
            self.closed = True

    class FakeConnection:
        def __init__(self):
            self.fake_cursor = FakeCursor()
            self.rolled_back = False
            self.closed = False

        def cursor(self):
            return self.fake_cursor

        def commit(self):
            pass

        def rollback(self):
            self.rolled_back = True

        def close(self):
            self.closed = True

    fake_connection = FakeConnection()

    monkeypatch.setattr(
        load_raw,
        "get_connection",
        lambda: fake_connection
    )

    monkeypatch.setattr(
        load_raw,
        "get_raw_files",
        lambda: [unknown_file]
    )

    with pytest.raises(ValueError):
        load_raw.load_all_raw_data()

    assert fake_connection.rolled_back is True
    assert fake_connection.closed is True
    assert fake_connection.fake_cursor.closed is True

