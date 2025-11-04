from django.contrib import admin
from .models import Category, Brand, Product, CompanyInfo

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active', 'created_at']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_featured', 'is_active', 'created_at']
    list_editable = ['is_featured', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'category', 'price', 'is_featured', 'is_new', 'is_active']
    list_filter = ['category', 'brand', 'is_featured', 'is_new', 'is_active']
    list_editable = ['is_featured', 'is_new', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'brand__name', 'category__name']

@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'tagline', 'email', 'phone']
