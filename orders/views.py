from django.views.generic.edit import CreateView

from orders.forms import CreateOrderForm

# Create your views here.
class CreateOrderView(CreateView):
    template_name = 'orders/order_create.html'
    form_class = CreateOrderForm