
from .models import Recipe, Category, Ingredient

def get_recipes_by_category(category_name):
    return Recipe.objects.filter(categories__name=category_name)

def get_recipes_by_ingredient(ingredient_name):
    return Recipe.objects.filter(ingredients__name=ingredient_name)
