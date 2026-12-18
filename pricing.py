
from catalog import get_unit_price


def calculate_line_total(product_id, quantity):
    unit_price = get_unit_price(product_id)
    return unit_price * quantity


def calculate_subtotal(items):
    subtotal = 0

    for product_id, quantity in items:
        line_total = calculate_line_total(product_id, quantity)
        subtotal = subtotal + line_total

    return subtotal
