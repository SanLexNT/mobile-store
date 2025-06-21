
from django.urls import path
from orders import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.CreateOrderView.as_view(), name='order_create'),
    path('success/', views.SucceesTemplateView.as_view(), name='create_success'),
    path('cancled/', views.CanceledTemplateView.as_view(), name='create_canceled')
]
