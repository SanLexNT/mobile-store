from django.urls import path
from products import views

app_name = 'products'

urlpatterns = [
    path('', views.products, name='index'),
    path('paginator/<int:page_number>/', views.products, name='paginator'),
    path('category/<int:category_id>/', views.products, name='category'),
    path('basket/add/<int:product_id>/', views.basket_add, name='basket_add'),
    path('basket/remove/<int:basket_id>/', views.basket_remove, name='basket_remove'),
]