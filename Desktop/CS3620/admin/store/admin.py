from django.contrib import admin
from .models import Product, Category, Tag

# Inline for Category Admin
class ProductInline(admin.TabularInline):
    model = Product
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [ProductInline] # Requirement: List products under category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category') # Requirement: list_display
    list_filter = ('category', 'tags') # Requirement: list_filter
    search_fields = ('name', 'description') # Requirement: search_fields

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_filter = ('product',) # Requirement: Product filter for tags