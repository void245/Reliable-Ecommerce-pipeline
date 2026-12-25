from src.db_connection import get_connection
connection = get_connection()

try:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT current_database(), current_user;
    """)

    result = cursor.fetchone()

    print(f"Connected to database: {result[0]}, as user: {result[1]}")
finally:
    cursor.close()
    connection.close()