def format_product_info(product_id, name, quantity, price):
    """
    Returns a well-formatted string containing product information.
    """
    return (
        f"Product Information:\n"
        f"ID: {product_id}\n"
        f"Name: {name}\n"
        f"Quantity: {quantity}\n"
        f"Price: ${price:.2f}"
    )
