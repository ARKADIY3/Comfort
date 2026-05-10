from django.contrib import admin
from .models import Category, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1  # сколько пустых полей показывать
    fields = ['image', 'is_main', 'order']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'parent']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    # Для удобного выбора родителя сгруппируем по деревьям – встроенный фильтр по родителю
    list_filter = ['parent']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['article', 'name', 'category', 'price', 'unit', 'stock', 'is_available']
    list_filter = ['category', 'is_available', 'unit']
    search_fields = ['article', 'name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
    fieldsets = (
        ('Основное', {
            'fields': ('category', 'article', 'name', 'slug', 'description')
        }),
        ('Цена и склад', {
            'fields': ('price', 'unit', 'stock', 'is_available')
        }),
    )
