
from django.contrib import admin
from .models import Recipe, Ingredient, Category

class IngredientInline(admin.TabularInline):
    model = Recipe.ingredients.through
    extra = 1

class CategoryInline(admin.TabularInline):
    model = Recipe.categories.through
    extra = 1

class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'instructions')
    list_filter = ('categories', 'ingredients')
    inlines = [IngredientInline, CategoryInline]
    exclude = ('ingredients', 'categories')

admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Ingredient)
admin.site.register(Category)
