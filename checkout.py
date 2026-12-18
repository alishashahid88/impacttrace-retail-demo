
from inventory import validate_stock
from pricing import calculate_subtotal
from discounts import calculate_member_discount
from shipping import calculate_shipping_fee


def create_order(items, is_member):
    validate_stock(items)

    subtotal = calculate_subtotal(items)

    discount = calculate_member_discount(
        subtotal,
        is_member
    )

    shipping = calculate_shipping_fee(subtotal)

    total = subtotal - discount + shipping

    order = {
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "total": total
    }

    return order
