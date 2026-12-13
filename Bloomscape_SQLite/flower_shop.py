from orders import LABOR_FEE, WRAPPER_FEE

def add_to_cart(cart, flower, quantity):
    quantity = int(quantity)
    if quantity <= 0:
        raise ValueError("Quantity must be at least 1.")
    if quantity > int(flower["quantity"]):
        raise ValueError(f"Only {flower['quantity']} {flower['name']}(s) are available.")

    code = flower["code"]
    if code in cart:
        new_quantity = cart[code]["quantity"] + quantity
        if new_quantity > int(flower["quantity"]):
            raise ValueError(f"Only {flower['quantity']} {flower['name']}(s) are available.")
        cart[code]["quantity"] = new_quantity
    else:
        cart[code] = {
            "code": code,
            "name": flower["name"],
            "quantity": quantity,
            "price": float(flower["price"]),
        }
    return cart

def calculate_total(cart, make_bouquet=False):
    subtotal = sum(
        item["quantity"] * item["price"]
        for item in cart.values()
    )

    labor = LABOR_FEE if make_bouquet else 0.0

    # Check whether the customer already selected a wrapper.
    has_wrapper = any(
        "wrapper" in item["name"].lower()
        or "kraft" in item["name"].lower()
        for item in cart.values()
    )

    wrapper = (
        WRAPPER_FEE
        if make_bouquet and not has_wrapper
        else 0.0
    )

    total = subtotal + labor + wrapper

    return (
        round(subtotal, 2),
        labor,
        wrapper,
        round(total, 2)
    )

def generate_receipt(receipt, customer):
    lines = [
        "              BLOOMSCAPE",
        "          FLOWER SHOP RECEIPT",
        "=" * 38,
        f"Order Number: {receipt['order_id']}",
        f"Customer: {customer['full_name']}",
        f"Email: {customer['email']}",
        f"Delivery: {receipt['delivery_address']}",
        "-" * 38,
        "ITEMS",
    ]
    for item in receipt["items"]:
        lines.append(
            f"{item['name']} ({item['code']}) x{item['quantity']} "
            f"@ P{item['price']:.2f} = P{item['line_total']:.2f}"
        )
    lines.extend([
        "-" * 38,
        f"Subtotal:             P{receipt['subtotal']:.2f}",
        f"Bouquet labor fee:    P{receipt['labor_fee']:.2f}",
        f"Wrapper fee:          P{receipt['wrapper_fee']:.2f}",
        f"TOTAL:                P{receipt['total']:.2f}",
        f"50% Down payment:     P{receipt['down_payment']:.2f}",
        f"Remaining balance:    P{receipt['remaining_balance']:.2f}",
        f"Payment method: {receipt['payment_method']}",
        "=" * 38,
        "Thank you for choosing Bloomscape!",
    ])
    return "\n".join(lines)
