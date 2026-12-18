
from catalog import is_known_product


PRODUCT_STOCK = {
    "notebook": 5,
    "pen": 10,
    "bag": 10
}


def is_in_stock(product_id, quantity):
    if not is_known_product(product_id):
        return False

    if product_id not in PRODUCT_STOCK:
        return False

    return quantity <= PRODUCT_STOCK[product_id]


def validate_stock(items):
    for product_id, quantity in items:
        if not is_in_stock(product_id, quantity):
            raise ValueError(
                "Insufficient stock for product: " + product_id
            )

    return True
