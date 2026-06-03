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
