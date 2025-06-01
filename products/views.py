from django.shortcuts import render, HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from .models import Category, Product, Basket

# Create your views here.
def index(request):
    return render(request, 'products/index.html', {'title': 'Главная'})

def products(request, category_id=None):
    title = 'Каталог'
    categories = Category.objects.all()
    products = Product.objects.all() if not category_id else Product.objects.filter(category_id=category_id)
    context = {
        'title': title,
        'products': products,
        'categories': categories
    }
    return render(request, 'products/products.html', context)

@login_required
def basket_add(request, product_id):
    product = Product.objects.get(id=product_id)
    baskets = Basket.objects.filter(user=request.user, product=product)

    if not baskets.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
    else:
        basket = baskets.first()
        basket.quantity += 1
        basket.save()

    return HttpResponseRedirect(request.META['HTTP_REFERER'])

@login_required
def basket_remove(request, basket_id):
    basket = Basket.objects.filter(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])
    