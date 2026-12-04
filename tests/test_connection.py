
import pytest
import database.connection as connection


def test_get_connection_raises_error_when_environment_variables_are_missing(
    monkeypatch
):
    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_USER",
        "DB_PASSWORD",
        "DB_NAME"
    ]

    for variable in required_variables:
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValueError, match="Missing environment variables"):
        connection.get_connection()


def test_get_connection_returns_mysql_connection(monkeypatch):
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "3306")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "test_password")
    monkeypatch.setenv("DB_NAME", "test_database")

    expected_connection = object()

    def fake_connect(**kwargs):
        assert kwargs["host"] == "localhost"
        assert kwargs["port"] == 3306
        assert kwargs["user"] == "test_user"
        assert kwargs["password"] == "test_password"
        assert kwargs["database"] == "test_database"

        return expected_connection

    monkeypatch.setattr(
        connection.mysql.connector,
        "connect",
        fake_connect
    )

    result = connection.get_connection()

    assert result is expected_connection
