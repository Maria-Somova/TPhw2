import pytest
from recipe import *

def test_ingredient_init():
    ing = Ingredient("flour", 500.0, "g")
    assert ing.name == "flour"
    assert ing.quantity == 500.0
    assert ing.unit == "g"

def test_ingredient_add():
    with pytest.raises(ValueError, match="Quantity must be float"):
        Ingredient("flour", -1, "g")

def test_ingredient_str():
    ingr = Ingredient("flour", 500.0, "g")
    assert str(ingr) == "flour: 500.0 g"

def test_ingredient_eq():
    ingr1 = Ingredient("flour", 500.0, "g")
    ingr2 = Ingredient("flour", 300.0, "g")
    assert ingr1 == ingr2

