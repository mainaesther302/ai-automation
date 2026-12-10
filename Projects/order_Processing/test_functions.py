
import pytest

from functions import calculate_total, calculate_discount


# TEST 1: Valid order total
def test_calculate_total():
    result = calculate_total(500, 6)
    assert result == 3000


# TEST 2: Reject negative price
def test_calculate_total_rejects_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-500, 3)


# TEST 3: Reject zero price
def test_calculate_total_rejects_zero_price():
    with pytest.raises(ValueError):
        calculate_total(0, 3)


# TEST 4: Reject zero quantity
def test_calculate_total_rejects_zero_quantity():
    with pytest.raises(ValueError):
        calculate_total(500, 0)


# TEST 5: Reject negative quantity
def test_calculate_total_rejects_negative_quantity():
    with pytest.raises(ValueError):
        calculate_total(500, -3)


# TEST 6: Valid discount calculation
def test_calculate_discount():
    discount_amount, final_price = calculate_discount(3000, 10)

    assert discount_amount == 300
    assert final_price == 2700


# TEST 7: Zero discount
def test_calculate_discount_zero_percent():
    discount_amount, final_price = calculate_discount(3000, 0)

    assert discount_amount == 0
    assert final_price == 3000


# TEST 8: Maximum discount
def test_calculate_discount_hundred_percent():
    discount_amount, final_price = calculate_discount(3000, 100)

    assert discount_amount == 3000
    assert final_price == 0


# TEST 9: Reject negative discount
def test_calculate_discount_rejects_negative_percentage():
    with pytest.raises(ValueError):
        calculate_discount(3000, -10)


# TEST 10: Reject discount above 100%
def test_calculate_discount_rejects_percentage_above_100():
    with pytest.raises(ValueError):
        calculate_discount(3000, 120)


# TEST 11: Reject negative total price
def test_calculate_discount_rejects_negative_total():
    with pytest.raises(ValueError):
        calculate_discount(-3000, 10)
