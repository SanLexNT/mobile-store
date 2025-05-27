from django.db import models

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