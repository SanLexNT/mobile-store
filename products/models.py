from django.db import models
from users.models import User

# Create your models here.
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

    def __str__(self):
        return f'{self.name} {self.ram}/{self.rom}'
    

class BasketManager(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self)
    
    def total_quantity(self):
        return sum(basket.quantity for basket in self)
    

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