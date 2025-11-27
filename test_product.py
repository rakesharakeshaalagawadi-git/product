from product import format_product_info

def test_format_product_info():
    product_id = "P123"
    name = "Laptop"
    quantity = 5
    price = 999.99

    expected_output = (
        "Product Information:\n"
        "ID: P123\n"
        "Name: Laptop\n"
        "Quantity: 5\n"
        "Price: $999.99"
    )

    assert format_product_info(product_id, name, quantity, price) == expected_output
