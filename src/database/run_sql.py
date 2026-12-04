
from pathlib import Path

from database.connection import get_connection


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def execute_sql_file(script_path: Path):

    if not script_path.exists():
        raise FileNotFoundError(f"SQL file not found: {script_path}")

    sql_script = script_path.read_text(encoding="utf-8")

    statements = [
        statement.strip()
        for statement in sql_script.split(";")
        if statement.strip()
    ]

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        for statement in statements:
            cursor.execute(statement)

        connection.commit()
        print(f"[OK] {script_path.name}")

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def run_one_staging_script(script_name: str):
    script_path = PROJECT_ROOT / "sql" / "staging" / script_name
    execute_sql_file(script_path)


def run_one_dimension_script(script_name: str):
    script_path = (
        PROJECT_ROOT
        / "sql"
        / "ddl"
        / "warehouse"
        / "warehouse"
        / script_name
    )
    execute_sql_file(script_path)
