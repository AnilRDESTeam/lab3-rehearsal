import pytest
from calc.pricing import add_shipping
def test_add_shipping_default():
    assert add_shipping(100) == 150
