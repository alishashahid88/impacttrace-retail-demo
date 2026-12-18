
def format_order_summary(order):
    summary = "Order Summary\n"
    summary = summary + "Subtotal: " + str(order["subtotal"]) + "\n"
    summary = summary + "Discount: " + str(order["discount"]) + "\n"
    summary = summary + "Shipping: " + str(order["shipping"]) + "\n"
    summary = summary + "Total: " + str(order["total"])

    return summary
