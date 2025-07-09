from rest_framework import serializers

from products.models import Product

class ProductSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        slug_field='name',
        read_only=True
    )
    class Meta:
        model = Product
        fields = ('id', 'name', 'processor', 'ram', 'rom', 'batery', 'image', 'price', 'category')