import pytest
from calc.pricing import add_tax, apply_discount
def test_add_tax_default():
    assert add_tax(100) == 118.0
def test_discount():
    assert apply_discount(200, 25) == 150.0
def test_discount_rejects_bad_percent():
    with pytest.raises(ValueError):
        apply_discount(100, 150)
