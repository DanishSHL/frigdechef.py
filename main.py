from models import Fridge, Recipe, ShoppingList, get_number


def load_recipes_from_txt(filename="recepten.txt"):
    recipes = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue

            parts = line.split("|")
            if len(parts) < 2:
                continue

            name = parts[0].strip()
            ingredients_part = parts[1].strip()
            instructions = (
                parts[2].strip()
                if len(parts) >= 3
                else "Geen bereidingswijze opgegeven."
            )

            ingredients = {}
            for pair in ingredients_part.split(","):
                pair = pair.strip()
                if ":" in pair:
                    ing_name, amount_text = pair.split(":", 1)
                    ing_name = ing_name.strip().lower()
                    amount_text = amount_text.strip()
                    if ing_name != "" and amount_text.isdigit():
                        ingredients[ing_name] = int(amount_text)

            if len(ingredients) > 0:
                recipes.append(Recipe(name, ingredients, instructions))

    return recipes


def show_fridge(fridge):
    if len(fridge.items) == 0:
        print("Your fridge is empty.")
        return
    print("\n--- Fridge ---")
    for name, amount in fridge.items.items():
        print(f"- {name}: {amount}")


def add_fridge_item(fridge):
    name = input("Ingredient name: ")
    amount = get_number("Amount: ")
    if name.strip() != "" and amount is not None and fridge.add_item(name, amount):
        print("Added!")
    else:
        print("Invalid name or amount.")


def remove_fridge_item(fridge):
    name = input("Ingredient to remove: ")
    if fridge.remove_item(name):
        print("Removed!")
    else:
        print("Item not found.")


def check_recipes(fridge, recipes, shopping_list):
    print("\n--- Recipes ---")
    if len(recipes) == 0:
        print("No recipes found in recepten.txt.")
        return

    for i, recipe in enumerate(recipes, start=1):
        missing = fridge.check_recipe(recipe.ingredients)
        if len(missing) == 0:
            print(f"{i}. {recipe.name} -> Ready to cook!")
        else:
            print(f"{i}. {recipe.name} -> Missing: {missing}")

    choice = get_number(
        "Pick a recipe number to view instructions & add missing items (0 to skip): "
    )
    if choice is not None and 1 <= choice <= len(recipes):
        selected = recipes[choice - 1]
        print(f"\n=== {selected.name} ===")
        print(f"Bereidingswijze: {selected.instructions}")

        missing = fridge.check_recipe(selected.ingredients)
        if len(missing) == 0:
            print("Nothing is missing - you can cook this right now!")
        else:
            print(f"Missing: {missing}")
            add = input("Add missing items to shopping list? (y/n): ").strip().lower()
            if add == "y":
                shopping_list.add_missing(missing)
                print("Missing items added to shopping list.")


def show_shopping_list(shopping_list, fridge):
    if len(shopping_list.items) == 0:
        print("Shopping list is empty.")
        return
    print("\n--- Shopping List ---")
    for name, amount in shopping_list.items.items():
        print(f"- {name}: {amount}")

    buy = input("Mark all as bought? (y/n): ").strip().lower()
    if buy == "y":
        shopping_list.buy_all(fridge)
        print("Moved items to your fridge!")


def main():
    fridge = Fridge()
    fridge.add_item("ei", 4)
    fridge.add_item("kaas", 1)
    fridge.add_item("pasta", 1)

    recipes = load_recipes_from_txt("recepten.txt")
    shopping_list = ShoppingList()

    while True:
        print("\n=== FridgeChef ===")
        print("1. Show fridge")
        print("2. Add item to fridge")
        print("3. Remove item from fridge")
        print("4. Check recipes")
        print("5. Shopping list")
        print("0. Quit")

        choice = input("Choice: ").strip()

        if choice == "1":
            show_fridge(fridge)
        elif choice == "2":
            add_fridge_item(fridge)
        elif choice == "3":
            remove_fridge_item(fridge)
        elif choice == "4":
            check_recipes(fridge, recipes, shopping_list)
        elif choice == "5":
            show_shopping_list(shopping_list, fridge)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Choose a number from 0 to 5.")


main()