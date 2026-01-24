from django.contrib import admin
from unicodedata import category

from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']   # что будет отображаться в админке
    prepopulated_fields = {'slug': ('name',)}   # чтобы слаг генерировался автоматически от name  и красиво по латинице отображался

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'created', 'updated', 'available']
    list_filter = ['available', 'created', 'updated', 'category']  # в админке как сортировать, по каким параметрам ?
    list_editable = ['price', 'available']   # что будет отображаться в админке
    prepopulated_fields = {'slug': ('name',)}