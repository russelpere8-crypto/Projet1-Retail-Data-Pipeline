
from ingestion.extract import get_raw_files
from database.connection import get_connection
from database.load_raw import load_csv_to_mysql, TABLE_MAPPING


def main():

    target_filename = "product_category_name_translation.csv"

    connection = None
    cursor = None

    try:
        files = get_raw_files()

        file_path = next(
            (file for file in files if file.name == target_filename),
            None
        )

        if file_path is None:
            raise FileNotFoundError(target_filename)

        table_name = TABLE_MAPPING[target_filename]

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(f"SELECT COUNT(*) FROM `{table_name}`")
        current_rows = cursor.fetchone()[0]

        if current_rows != 0:
            raise RuntimeError(
                f"La table {table_name} n'est pas vide."
            )

        print(f"Starting test: {target_filename}")
        print(f"Destination: {table_name}")

        inserted_rows = load_csv_to_mysql(
            file_path,
            table_name,
            cursor
        )
        connection.commit()

        print("TEST LOADING SUCCESSFUL!")
        print(f"Rows inserted: {inserted_rows}")

    except Exception as error:

        if connection is not None:
            connection.rollback()

        print("TEST LOADING FAILED!")
        print(f"Error: {error}")

        raise

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
