from django.views.generic.edit import CreateView

from django.urls import reverse_lazy

from orders.forms import CreateOrderForm

# Create your views here.
class CreateOrderView(CreateView):
    template_name = 'orders/order_create.html'
    form_class = CreateOrderForm
    success_url = reverse_lazy('orders:order_create')

    def form_valid(self, form):
        form.instance.initiator = self.request.user
        return super(CreateOrderView, self).form_valid(form)
    