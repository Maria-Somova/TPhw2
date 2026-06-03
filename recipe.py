class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self._quantity = None
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self) -> float:
        return self._quantity

    @quantity.setter
    def quantity(self, val):
        try:
            value = float(val)
        except ValueError:
            raise ValueError("Quantity must be float")
        if value <= 0:
            raise ValueError("Quantity must be positive")
        self._quantity = value

        def __str__(self) -> str:
            return f"{self.name}: {self.quantity} {self.unit}"

        def __repr__(self) -> str:
            return f"Ingredient({self.name}, {self.quantity}, {self.unit})"

        def __eq__(self, other) -> bool:
            if not isinstance(other, Ingredient):
                return False
            return (self.name == other.name) and (self.unit == other.unit)

class Recipe:
    def __init__(self, title: str, ingredients: list = None):
        self.title = title
        self.ingredients = []
        if ingredients:
            for ingredient in ingredients:
                self.add_ingredient(ingredient)

    def add_ingredient(self, ingredient: Ingredient):
        for ingr in self.ingredients:
            if ingr == ingredient:
                ingr.quantity += ingredient.quantity
                return
        self.ingredients.append(ingredient)

        @staticmethod
        def is_valid_ratio(ratio) -> bool:
            if isinstance(ratio, (int, float) and not isinstance(ratio, bool)):
                return ratio > 0
            return False

        def scale(self, ratio: float):
            if not self.is_valid_ratio(ratio):
                raise ValueError("Invalid ratio")
            scaled_ing = [
                Ingredient(ingr.name, ingr.quantity * ratio, ingr.unit)
                for ingr in self.ingredients
            ]
            return self.__class__(self.title, scaled_ing)

        def __len__(self) -> int:
            return len(self.ingredients)

        def __str__(self) -> str:
            ingr = "\n".join([f" - {i}" for i in self.ingredients])
            return f"Recipe: {self.title}\nIngredients:\n{ingr}"

class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float):
        if not isinstance(portions, (int, float)) or portions <= 0:
            raise ValueError("Portions must be positive")
        scaled_rec = recipe.scale(portions)
        for ingr in scaled_rec.ingredients:
            self._items.append((ingr, recipe.title))

    def remove_recipe(self, title: str):
        self._items.remove(item for item in self._items if item[1] != title)

    def get_list(self) -> list:
        total = {}
        for ingr, _ in self._items:
            key = (ingr.name, ingr.unit)
            if key in total:
                total[key] += ingr.quantity
            else:
                total[key] = ingr.quantity
        res = [
            Ingredient(name, quantity, unit)
            for (name, quantity), unit in total.items()
        ]
        res.sort(key=lambda x: x.name)
        return res
    def __add__(self, other):
        if not isinstance(other, ShoppingList):
            raise TypeError("Can only add ShoppingList")
        comb = ShoppingList()
        comb._items = self._items.copy() + other._items.copy()
        return comb

class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients: list = None):
        self.diet_type = diet_type
        super().__init__(title, ingredients)

    def scale(self, ratio: float):
        if not self.is_valid_ratio(ratio):
            raise ValueError("Invalid ratio")
        scaled_ingr = [
            Ingredient(ingr.name, ingr.quantity * ratio, ingr.unit)
            for ingr in self.ingredients
        ]
        return DietaryRecipe(self.title, self.diet_type, scaled_ingr)

    def __str__(self) -> str:
        parent = super().__str__()
        return parent.replace("Recipe", f"{self.diet_type} Recipe:")