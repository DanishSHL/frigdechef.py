class Fridge:
    def __init__(self):
        self.items = {}  

    def add_item(self, name, amount):
        name = name.strip().lower()
        if amount <= 0:
            return False
        if name in self.items:
            self.items[name] += amount
        else:
            self.items[name] = amount
        return True

    def remove_item(self, name):
        name = name.strip().lower()
        if name in self.items:
            del self.items[name]
            return True
        return False

    def check_recipe(self, recipe_ingredients):
        missing = {}
        for name, needed in recipe_ingredients.items():
            have = self.items.get(name, 0)
            if have < needed:
                missing[name] = needed - have
        return missing


class Recipe:
    def __init__(self, name, ingredients, instructions=""):
        self.name = name.strip().title()
        self.ingredients = ingredients 
        self.instructions = instructions.strip()


class ShoppingList:
    def __init__(self):
        self.items = {}

    def add_missing(self, missing):
        for name, amount in missing.items():
            if name in self.items:
                self.items[name] += amount
            else:
                self.items[name] = amount

    def buy_all(self, fridge):
        for name, amount in self.items.items():
            fridge.add_item(name, amount)
        self.items.clear()


def get_number(prompt_text):
    raw = input(prompt_text).strip()
    if raw.isdigit():
        return int(raw)
    return None