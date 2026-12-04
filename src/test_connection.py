
from database.connection import get_connection


def main():
    connection = None

    try:
        connection = get_connection()

        if connection.is_connected():
            print("MYSQL CONNECTION SUCCESSFUL!")

            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE(), VERSION()")

            result = cursor.fetchone()

            print(f"Database: {result[0]}")
            print(f"MySQL version: {result[1]}")

            cursor.close()

    except Exception as error:
        print("MYSQL CONNECTION FAILED!")
        print(f"Error: {error}")

    finally:
        if connection is not None and connection.is_connected():
            connection.close()
            print("Connection closed.")


if __name__ == "__main__":
    main()
