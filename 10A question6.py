class Recipe:
    def __init__(self, name, ingredients, instructions):
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions
class RecipeBook:
    def __init__(self):
        self.recipes = []

    def add_recipe(self, name, ingredients, instructions):
        new_recipe = Recipe(name, ingredients, instructions)
        self.recipes.append(new_recipe)
        return new_recipe
    def find_recipe(self, name):
        for recipe in self.recipes:
            if recipe.name == name:
                print(f"ingredients: {recipe.ingredients}")
                print(f"instructions: {recipe.instructions}")
            else:
                print("None")

recipe_book = RecipeBook()
recipe_book.add_recipe("Pancakes", ["flour", "eggs", "milk"], "Mix all ingredients and fry.")
recipe_book.find_recipe("Pancakes")
