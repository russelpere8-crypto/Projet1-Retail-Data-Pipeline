
from ingestion.extract import get_raw_files
from database.connection import get_connection
from database.load_raw import load_csv_to_mysql, TABLE_MAPPING


def main():

    connection = None
    cursor = None

    already_loaded = "product_category_name_translation.csv"

    try:
        connection = get_connection()
        cursor = connection.cursor()

        files = get_raw_files()

        total_rows = 0

        for file_path in files:

            if file_path.name == already_loaded:
                print(f"SKIPPED: {file_path.name} (already loaded)")
                continue

            table_name = TABLE_MAPPING.get(file_path.name)

            if table_name is None:
                raise ValueError(
                    f"No table mapping found for {file_path.name}"
                )

            cursor.execute(
                f"SELECT COUNT(*) FROM `{table_name}`"
            )

            current_rows = cursor.fetchone()[0]

            if current_rows > 0:
                print(
                    f"SKIPPED: {table_name} already contains "
                    f"{current_rows} rows."
                )
                continue
            print(f"Loading: {file_path.name}")
            print(f"Destination: {table_name}")

            try:
                inserted_rows = load_csv_to_mysql(
                    file_path,
                    table_name,
                    cursor
                )
                connection.commit()

                total_rows += inserted_rows

                print(f"SUCCESS: {inserted_rows} rows inserted")

            except Exception:
                connection.rollback()
                raise

        print("RAW LOADING PROCESS FINISHED")
        print(f"Total rows inserted during this run: {total_rows}")

    except Exception as error:

        print("RAW LOADING FAILED!")
        print(f"Error: {error}")

        raise

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
