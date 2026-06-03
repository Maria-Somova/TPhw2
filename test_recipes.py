import pytest
from recipe import *

def test_ingredient_init():
    ing = Ingredient("flour", 500.0, "g")
    assert ing.name == "flour"
    assert ing.quantity == 500.0
    assert ing.unit == "g"

def test_ingredient_error():
    with pytest.raises(ValueError, match="Quantity must be float"):
        Ingredient("flour", -1, "g")

def test_ingredient_str():
    ingr = Ingredient("flour", 500.0, "g")
    assert str(ingr) == "flour: 500.0 g"

def test_ingredient_eq():
    ingr1 = Ingredient("flour", 500.0, "g")
    ingr2 = Ingredient("flour", 300.0, "g")
    assert ingr1 == ingr2

def test_recipe_init():
    ingr = Ingredient("flour", 500.0, "g")
    recipe = Recipe("food", ingr)
    assert recipe.title == "food"
    assert len(recipe.ingredients) == 1

def test_recipe_add():
    recipe = Recipe("food")
    ingr = Ingredient("flour", 500.0, "g")
    recipe.add_ingredient(ingr)
    assert len(recipe) == 1
    assert recipe.ingredients[0].name == "flour"

def test_recipe_scale():
    ingr = Ingredient("flour", 500.0, "g")
    recipe = Recipe("food", [ingr])
    scaled = recipe.scale(2)
    assert scaled.ingredients[0].quantity == 1000.0

def test_recipe_error():
    with pytest.raises(ValueError, match="Invalid ratio"):
        Ingredient("flour", -1, "g")

def test_recipe_len():
    recipe = Recipe("food", [Ingredient("flour", 500.0, "g")])
    assert len(recipe) == 1

