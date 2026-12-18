
def calculate_member_discount(subtotal, is_member):
    if is_member and subtotal >= 100:
        return (subtotal * 10) // 100

    return 0
