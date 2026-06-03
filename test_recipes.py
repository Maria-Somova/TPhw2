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

def test_shopping_add():
    s = ShoppingList()
    recipe = Recipe("food", [Ingredient("flour", 500.0, "g")])
    s.add_recipe(recipe, 2)
    assert len(s) == 2

def test_shopping_error():
    s = ShoppingList()
    recipe = Recipe("food")
    with pytest.raises(ValueError, match="Invalid ingredient"):
        s.add_recipe(recipe, 0)

def test_shopping_remove():
    s = ShoppingList()
    r1 = Recipe("food1", [Ingredient("flour1", 500.0, "g")])
    r2 = Recipe("food2", [Ingredient("flour2", 300.0, "g")])
    s.add_recipe(r1, 1)
    s.add_recipe(r2, 1)
    s.remove_recipe("food1")
    assert len(s) == 1

def test_shopping_sort():
    s = ShoppingList()
    r1 = Recipe("food2", [Ingredient("flour2", 500.0, "g")])
    r2 = Recipe("food1", [Ingredient("flour1", 300.0, "g")])
    s.add_recipe(r1, 1)
    s.add_recipe(r2, 1)
    res = s.get_list()
    assert len(res) == 2
    assert res[0].ingredients[0].name == "flour1"

