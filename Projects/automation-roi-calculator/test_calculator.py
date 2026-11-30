import pytest
from calculator import calculate_roi

# Test cases for the calculate_roi function
# Normal case
def test_80_percent():
    result = calculate_roi(10, 30, 22, 80)
    assert result == pytest.approx((6600, 110.0, 88.0, 22.0, 80.0))

# Zero Autoation
def test_0_percent():
    result = calculate_roi(10, 30, 22, 0)
    assert result == pytest.approx((6600, 110.0, 0.0, 110.0, 0.0))

# Full Automation
def test_100_percent():
    result = calculate_roi(10, 30, 22, 100)
    assert result == pytest.approx((6600, 110.0, 110.0, 0.0, 100.0))

# One Employee
def test_single_employee():
    result = calculate_roi(1, 60, 20, 50)
    assert result == pytest.approx((1200, 20.0, 10.0, 10.0, 50.0))

# Fraction Automation
def test_decimal_percent():
    result = calculate_roi(10, 30, 22, 75.5)
    assert result == pytest.approx((6600, 110.0, 83.05, 26.95, 75.5))


def test_negative_employees():
    with pytest.raises(ValueError):
        calculate_roi(-5, 30, 22, 80)

def test_zero_minutes():
    with pytest.raises(ValueError):
        calculate_roi(10, 0, 22, 80)

def test_invalid_workdays():
    with pytest.raises(ValueError):
        calculate_roi(10, 30, 32, 80)

def test_invalid_percentage():
    with pytest.raises(ValueError):
        calculate_roi(10, 30, 22, 101)