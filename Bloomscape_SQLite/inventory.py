import sqlite3
from database import get_connection, init_db

def get_all_flowers():
    try:
        init_db()
        with get_connection() as connection:
            rows = connection.execute("""
                SELECT product_id, code, name, quantity, price
                FROM products ORDER BY code
            """).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as error:
        print("Could not load inventory:", error)
        return []

def get_flower_by_code(code):
    try:
        with get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM products WHERE code = ?", (code,)
            ).fetchone()
            return dict(row) if row else None
    except sqlite3.Error as error:
        print("Could not find flower:", error)
        return None
