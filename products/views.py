from django.shortcuts import render
from .models import Category, Product

# Create your views here.
def index(request):
    return render(request, 'products/index.html', {'title': 'Главная'})

def products(request):
    # import debugpy
    # debugpy.breakpoint()
    title = 'Каталог'
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {
        'title': title,
        'products': products,
        'categories': categories
    }
    return render(request, 'products/products.html', context)