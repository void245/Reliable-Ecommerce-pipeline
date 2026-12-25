import psycopg2
from src.config import DB_CONFIG

def get_connection():
    """
    Establishes a connection to the PostgreSQL database using the configuration from DB_CONFIG.

    Returns:
        connection: A psycopg2 connection object to the PostgreSQL database.
    """
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        print("Database connection established successfully.")
        return connection
    except psycopg2.Error as e:
        print(f"Error connecting to the database: {e}")
        raise
    