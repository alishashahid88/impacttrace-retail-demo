
import pytest

from catalog import get_unit_price
from pricing import calculate_line_total, calculate_subtotal
from discounts import calculate_member_discount
from shipping import calculate_shipping_fee
from inventory import is_in_stock, validate_stock
from checkout import create_order


# BR-01: Line total equals unit price multiplied by quantity.

def test_three_notebooks_have_line_total_of_60():
    assert calculate_line_total("notebook", 3) == 60


# BR-02: Members receive 10% discount at subtotal 100 or above.

def test_member_gets_no_discount_at_subtotal_99():
    assert calculate_member_discount(99, True) == 0


def test_member_gets_10_percent_discount_at_subtotal_100():
    assert calculate_member_discount(100, True) == 10


def test_nonmember_gets_no_discount_at_subtotal_100():
    assert calculate_member_discount(100, False) == 0


# BR-03: Shipping is 5 below 100 and free at 100 or above.

def test_shipping_fee_is_5_at_subtotal_99():
    assert calculate_shipping_fee(99) == 5


def test_shipping_is_free_at_subtotal_100():
    assert calculate_shipping_fee(100) == 0



# BR-04: Requested quantity cannot exceed available stock.

def test_checkout_accepts_five_notebooks():
    order = create_order([("notebook", 5)], False)

    assert order["subtotal"] == 100
    assert order["total"] == 100


def test_checkout_rejects_six_notebooks():
    with pytest.raises(ValueError, match="Insufficient stock"):
        create_order([("notebook", 6)], True)

# Combined checkout tests.

def test_member_buying_two_bags_pays_90():
    order = create_order([("bag", 2)], True)

    assert order == {
        "subtotal": 100,
        "discount": 10,
        "shipping": 0,
        "total": 90
    }


def test_nonmember_buying_one_notebook_pays_25():
    order = create_order([("notebook", 1)], False)

    assert order == {
        "subtotal": 20,
        "discount": 0,
        "shipping": 5,
        "total": 25
    }


# Reporting test.

def test_order_summary_formats_breakdown():
    order = {
        "subtotal": 100,
        "discount": 10,
        "shipping": 0,
        "total": 90
    }

    from reporting import format_order_summary

    summary = format_order_summary(order)

    assert "Subtotal: 100" in summary
    assert "Discount: 10" in summary
    assert "Shipping: 0" in summary
    assert "Total: 90" in summary
