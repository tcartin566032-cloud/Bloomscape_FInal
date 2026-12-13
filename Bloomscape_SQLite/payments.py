def calculate_payment(total):
    """Calculate the 50% down payment and remaining balance."""
    down_payment = round(float(total) * 0.50, 2)
    remaining_balance = round(float(total) - down_payment, 2)
    return down_payment, remaining_balance
