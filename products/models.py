import stripe

from django.db import models
from django.conf import settings

from users.models import User

stripe.api_key = settings.STRIPE_SECRET_KEY


class Category(models.Model):
    name = models.CharField(max_length=128, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    image = models.ImageField(upload_to='products_images')
    name = models.CharField(max_length=256)
    processor = models.CharField(max_length=128)
    ram = models.PositiveIntegerField(default=1)
    rom = models.PositiveIntegerField(default=1)
    batery = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stripe_product_price_id = models.CharField(max_length=128, null=True, blank=True)

    def __str__(self):
        return f'{self.name} {self.ram}/{self.rom}'
    
    def save(self, force_insert = False, force_update = False, using = None, update_fields = None):
        if not self.stripe_product_price_id:
            self_product_price = self.create_stripe_product_price()
            self.stripe_product_price_id = self_product_price['id']
        super().save(force_insert = False, force_update = False, using = None, update_fields = None)
    
    def create_stripe_product_price(self):
        stripe_product = stripe.Product.create(name=self.name)
        stripe_product_price = stripe.Price.create(
            product=stripe_product,
            unit_amount=round(self.price * 100),
            currency='rub'
        )
        return stripe_product_price


class BasketManager(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self)

    def total_quantity(self):
        return sum(basket.quantity for basket in self)
    
    def stripe_products(self):
        line_items = []
        for basket in self:
            item = {
                'price': basket.product.stripe_product_price_id,
                'quantity': basket.quantity
            }
            line_items.append(item)
        return line_items


class Basket(models.Model):
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    created_timestamp = models.DateTimeField(auto_now_add=True)

    objects = BasketManager.as_manager()

    def __str__(self):
        return f'Корзина для {self.user.username} | товар {self.product}'

    def sum(self):
        return self.product.price * self.quantity
    
    def to_json(self):
        return {
            'product_name': self.product.name,
            'quantity': self.quantity,
            'sum': float(self.sum())
        }
