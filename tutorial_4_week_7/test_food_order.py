
import pytest
from food_order import food_order


# Test if the total food order is equal to 20
def test_order1():
    assert food_order(10, 2) == 20


# Test if the total food order is equal to 30
def test_order2():
    assert food_order(10, 3) == 30


# Test if the total food order is equal to 100
def test_order3():
    assert food_order(20, 5) == 100


# Test if the total food order is equal to 10
def test_order4():
    assert food_order(5, 2) == 10


# Test invalid price
def test_invalid_price():
    with pytest.raises(ValueError, match="Invalid price"):
        food_order("invalid price", 2)


# Test invalid quantity
def test_invalid_quantity():
    with pytest.raises(ValueError, match="Invalid quantity"):
        food_order(10, "invalid quantity")
