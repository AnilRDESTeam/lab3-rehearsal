import pytest
from calc.pricing import add_shipping
def test_add_shipping_default():
    assert add_shipping(100) == 150
def test_add_shipping_rejects_negative_fee():
    with pytest.raises(ValueError):
        add_shipping(100, -60)
