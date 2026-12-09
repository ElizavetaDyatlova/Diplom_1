import pytest
from praktikum.bun import Bun

@pytest.mark.parametrize("name, price", [
    ("Краторная булка N-200i", 1255.0),
    ("Флюоресцентная булка R2-D3", 988.0),
    ("Пустая булка", 0.0),
])
def test_bun_get_name_and_price(name, price):
    bun = Bun(name, price)
    
    assert bun.get_name() == name
    assert bun.get_price() == price