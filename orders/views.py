import stripe

from django.views.generic.base import TemplateView
from django.views.generic.edit import CreateView
from django.conf import settings
from django.http import HttpResponseRedirect
from django.urls import reverse, reverse_lazy

from http import HTTPStatus

from common.views import TitleMixin
from orders.forms import CreateOrderForm

stripe.api_key = settings.STRIPE_SECRET_KEY

class SucceesTemplateView(TitleMixin, TemplateView):
    template_name = 'orders/success.html'
    title = 'Спасибо за заказ!'


class CanceledTemplateView(TemplateView):
    template_name = 'orders/cancel.html'


# Create your views here.
class CreateOrderView(TitleMixin, CreateView):
    template_name = 'orders/order_create.html'
    form_class = CreateOrderForm
    success_url = reverse_lazy('orders:order_create')
    title = 'Оформление заказа'

    def post(self, request, *args, **kwargs):
        super(CreateOrderView, self).post(request, *args, **kwargs)
        checkout_session = stripe.checkout.Session.create(
            line_items=[
                {
                    'price': 'price_1RcPMaFbQZob6rwCvR6secRM',
                    'quantity': 1,
                },
            ],
            mode='payment',
            success_url='{}{}'.format(settings.DOMAIN_NAME, reverse('orders:create_success')),
            cancel_url='{}{}'.format(settings.DOMAIN_NAME, reverse('orders:create_canceled')),
        )
        return HttpResponseRedirect(checkout_session.url, status=HTTPStatus.SEE_OTHER)

    def form_valid(self, form):
        form.instance.initiator = self.request.user
        return super(CreateOrderView, self).form_valid(form)
    