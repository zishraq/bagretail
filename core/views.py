from django.shortcuts import render
from .models import Category, Brand, Product, CompanyInfo

def home(request):
    """Main landing page view"""
    context = {
        'company': CompanyInfo.load(),
        'categories': Category.objects.filter(is_active=True)[:6],
        'featured_products': Product.objects.filter(is_featured=True, is_active=True)[:8],
        'new_products': Product.objects.filter(is_new=True, is_active=True)[:4],
        'featured_brands': Brand.objects.filter(is_featured=True, is_active=True)[:6],
    }
    return render(request, 'core/home.html', context)
