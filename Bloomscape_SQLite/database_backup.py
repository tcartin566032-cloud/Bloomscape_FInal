import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("bloomscape.db")

def get_connection():
    print("\n========== DATABASE CHECK ==========")
    print("DATABASE FILE:", DB_PATH.resolve())

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    columns = connection.execute(
        "PRAGMA table_info(customers)"
    ).fetchall()

    print("CUSTOMER COLUMNS:")
    for column in columns:
        print(column["name"])

    print("====================================\n")

    return connection

def init_db():
    """Create tables and insert starter flowers the first time the app runs."""
    with get_connection() as connection:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            phone TEXT NOT NULL,
            delivery_address TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0 CHECK(quantity >= 0),
            price REAL NOT NULL CHECK(price >= 0)
        );

        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            delivery_address TEXT NOT NULL,
            subtotal REAL NOT NULL,
            is_bouquet INTEGER NOT NULL DEFAULT 0,
            labor_fee REAL NOT NULL DEFAULT 0,
            wrapper_fee REAL NOT NULL DEFAULT 0,
            total_amount REAL NOT NULL,
            down_payment REAL NOT NULL,
            remaining_balance REAL NOT NULL,
            payment_method TEXT NOT NULL CHECK(payment_method IN ('Cash','Card','GCash')),
            payment_status TEXT NOT NULL DEFAULT 'Down payment due',
            order_status TEXT NOT NULL DEFAULT 'Pending'
                CHECK(order_status IN ('Pending','Completed','Cancelled')),
            FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            flower_code TEXT NOT NULL,
            flower_name TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity > 0),
            unit_price REAL NOT NULL,
            line_total REAL NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id),
            FOREIGN KEY(product_id) REFERENCES products(product_id)
        );

        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            payment_method TEXT NOT NULL CHECK(payment_method IN ('Cash','Card','GCash')),
            payment_status TEXT NOT NULL DEFAULT 'Pending',
            payment_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(order_id) REFERENCES orders(order_id)
        );
        """)

        starter_flowers = [
            ("F01", "Rose", 10, 50.00),
            ("F02", "Tulip", 15, 75.00),
            ("F03", "Sunflower", 12, 60.00),
            ("F04", "Daisy", 20, 35.00),
            ("F05", "Lily", 8, 90.00),
        ]
        connection.executemany("""
            INSERT OR IGNORE INTO products (code, name, quantity, price)
            VALUES (?, ?, ?, ?)
        """, starter_flowers)

def test_connection():
    try:
        init_db()
        with get_connection() as connection:
            connection.execute("SELECT 1").fetchone()
        return True
    except sqlite3.Error as error:
        print("SQLite database error:", error)
        return False
