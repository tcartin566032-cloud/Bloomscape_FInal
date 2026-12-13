print("CUSTOMER.PY LOADED:", __file__)
import hashlib
import hmac
import secrets
import sqlite3
from database import get_connection


def _hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200_000
    )

    return password_hash.hex(), salt.hex()


def register_customer(full_name, email, phone, delivery_address, password):
    try:
        password_hash, salt = _hash_password(password)

        with get_connection() as connection:
            connection.execute("""
                INSERT INTO customers
                (full_name, email, phone, delivery_address,
                 password_hash, salt)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                full_name,
                email.strip().lower(),
                phone,
                delivery_address,
                password_hash,
                salt
            ))

        return True, "Registration successful. You can now log in."

    except sqlite3.IntegrityError:
        return False, "That email address is already registered."

    except sqlite3.Error as error:
        return False, f"Registration failed: {error}"


def login_customer(email, password):
    try:
        with get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM customers WHERE email = ?",
                (email.strip().lower(),)
            ).fetchone()

        if row is None:
            return None, "Invalid email or password."

        customer = dict(row)

        salt = bytes.fromhex(customer["salt"])

        entered_hash, _ = _hash_password(password, salt)

        if not hmac.compare_digest(
            entered_hash,
            customer["password_hash"]
        ):
            return None, "Invalid email or password."

        return {
            "customer_id": customer["customer_id"],
            "full_name": customer["full_name"],
            "email": customer["email"],
            "phone": customer["phone"],
            "delivery_address": customer["delivery_address"],
        }, "Login successful."

    except sqlite3.Error as error:
        return None, f"Login failed: {error}"
