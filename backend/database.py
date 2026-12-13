
import sqlite3

from pathlib import Path

DATABASE_NAME = str(Path(__file__).resolve().parent / "tiffinflow.db")

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            office_name TEXT NOT NULL,
            kitchen TEXT NOT NULL,
            veg_quantity INTEGER DEFAULT 0,
            nonveg_quantity INTEGER DEFAULT 0,
            order_time TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_table()
    print("Database and orders table created successfully!")
