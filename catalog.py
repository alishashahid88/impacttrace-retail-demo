
PRODUCT_PRICES = {
    "notebook": 20,
    "pen": 5,
    "bag": 50
}


def get_unit_price(product_id):
    if product_id not in PRODUCT_PRICES:
        raise ValueError("Unknown product: " + product_id)

    return PRODUCT_PRICES[product_id]


def is_known_product(product_id):
    return product_id in PRODUCT_PRICES
