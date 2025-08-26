from django.contrib import admin

from .models import Basket, Category, Product

# Register your models here.
admin.site.register(Category)
admin.site.register(Basket)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'processor', 'price')
    list_filter = ('processor', 'category')
    search_fields = ('name', )


