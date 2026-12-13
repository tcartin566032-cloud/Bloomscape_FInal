import sqlite3
from database import get_connection
from payments import calculate_payment

LABOR_FEE = 50.00
WRAPPER_FEE = 30.00

def create_order(customer_id, cart_items, delivery_address, make_bouquet, payment_method):
    """Save an order and its items atomically, then deduct the stock."""
    if not cart_items:
        return False, "Your cart is empty.", None

    try:
        with get_connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            subtotal = 0.0
            checked_items = []

            for item in cart_items:
                product = connection.execute("""
                    SELECT product_id, code, name, quantity, price
                    FROM products WHERE code = ?
                """, (item["code"],)).fetchone()

                if product is None:
                    raise ValueError(f"Flower {item['code']} no longer exists.")

                quantity = int(item["quantity"])
                if quantity <= 0:
                    raise ValueError("Flower quantity must be greater than zero.")
                if product["quantity"] < quantity:
                    raise ValueError(
                        f"Not enough stock for {product['name']}. "
                        f"Available: {product['quantity']}."
                    )

                line_total = float(product["price"]) * quantity
                subtotal += line_total
                checked_items.append({
                    "product_id": product["product_id"],
                    "code": product["code"],
                    "name": product["name"],
                    "quantity": quantity,
                    "price": float(product["price"]),
                    "line_total": line_total,
                })

            # Check if a wrapper is already included in the order.
            has_wrapper = any(
                "wrapper" in item["name"].lower()
                or "kraft" in item["name"].lower()
                for item in checked_items
            )

            labor_fee = LABOR_FEE if make_bouquet else 0.0

            wrapper_fee = (
                WRAPPER_FEE
                if make_bouquet and not has_wrapper
                else 0.0
            )

            total = round(subtotal + labor_fee + wrapper_fee, 2)
            down_payment, remaining_balance = calculate_payment(total)

            cursor = connection.execute("""
                INSERT INTO orders
                (customer_id, delivery_address, subtotal, is_bouquet,
                 labor_fee, wrapper_fee, total_amount, down_payment,
                 remaining_balance, payment_method, payment_status, order_status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                customer_id, delivery_address.strip(), subtotal, int(make_bouquet),
                labor_fee, wrapper_fee, total, down_payment, remaining_balance,
                payment_method, "Down payment due", "Pending"
            ))
            order_id = cursor.lastrowid

            for item in checked_items:
                connection.execute("""
                    INSERT INTO order_items
                    (order_id, product_id, flower_code, flower_name,
                     quantity, unit_price, line_total)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    order_id, item["product_id"], item["code"], item["name"],
                    item["quantity"], item["price"], item["line_total"]
                ))
                connection.execute("""
                    UPDATE products SET quantity = quantity - ?
                    WHERE product_id = ?
                """, (item["quantity"], item["product_id"]))

            connection.execute("""
                INSERT INTO payments
                (order_id, amount, payment_method, payment_status)
                VALUES (?, ?, ?, ?)
            """, (order_id, down_payment, payment_method, "Pending"))

        receipt = {
            "order_id": order_id,
            "items": checked_items,
            "subtotal": subtotal,
            "labor_fee": labor_fee,
            "wrapper_fee": wrapper_fee,
            "is_bouquet": bool(make_bouquet),
            "total": total,
            "down_payment": down_payment,
            "remaining_balance": remaining_balance,
            "payment_method": payment_method,
            "delivery_address": delivery_address.strip(),
        }
        return True, "Order placed successfully.", receipt

    except (sqlite3.Error, ValueError) as error:
        return False, str(error), None

def get_customer_orders(customer_id):
    try:
        with get_connection() as connection:
            rows = connection.execute("""
                SELECT order_id, order_date, total_amount, down_payment,
                       remaining_balance, payment_method, payment_status, order_status
                FROM orders WHERE customer_id = ?
                ORDER BY order_date DESC
            """, (customer_id,)).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as error:
        print("Could not load orders:", error)
        return []

def cancel_order(order_id, customer_id):
    """Only pending orders can be cancelled. Their flower stock is restored."""
    try:
        with get_connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            order = connection.execute("""
                SELECT order_id, order_status FROM orders
                WHERE order_id = ? AND customer_id = ?
            """, (order_id, customer_id)).fetchone()

            if order is None:
                raise ValueError("Order not found.")
            if order["order_status"] != "Pending":
                raise ValueError("Only pending orders can be cancelled.")

            items = connection.execute("""
                SELECT product_id, quantity FROM order_items WHERE order_id = ?
            """, (order_id,)).fetchall()

            for item in items:
                connection.execute("""
                    UPDATE products SET quantity = quantity + ?
                    WHERE product_id = ?
                """, (item["quantity"], item["product_id"]))

            connection.execute("""
                UPDATE orders SET order_status = 'Cancelled'
                WHERE order_id = ? AND customer_id = ?
            """, (order_id, customer_id))
            connection.execute("""
                UPDATE payments SET payment_status = 'Cancelled'
                WHERE order_id = ?
            """, (order_id,))

        return True, f"Order #{order_id} has been cancelled. Flower stock was restored."
    except (sqlite3.Error, ValueError) as error:
        return False, str(error)
