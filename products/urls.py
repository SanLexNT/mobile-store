from django.urls import path

from products import views

app_name = 'products'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='index'),
    path('paginator/<int:page>/', views.ProductListView.as_view(), name='paginator'),
    path('category/<int:category_id>/', views.ProductListView.as_view(), name='category'),
    path('basket/add/<int:product_id>/', views.basket_add, name='basket_add'),
    path('basket/remove/<int:basket_id>/', views.basket_remove, name='basket_remove'),
]
