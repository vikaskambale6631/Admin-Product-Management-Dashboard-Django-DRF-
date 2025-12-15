from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import ProductCategory, Product

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_active', 'created_at')
    search_fields = ('name',)
    list_filter = ('is_active',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'tag', 'category', 'is_active', 'created_at')
    search_fields = ('name',)
    list_filter = ('tag', 'is_active', 'category')
