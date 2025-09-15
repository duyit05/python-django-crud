from rest_framework import serializers
from .models import Product, Order, OrderItem


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # Những fields cần trả response
        fields = (
            'id',
            'name',
            'description',
            'price',
            'stock',
            'image'
        )

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0")
        return value


class OrderItemSerializer(serializers.ModelSerializer):
    # Lấy file của product cần hiển thị trong orderItem
    product_id = serializers.IntegerField(source='product.id')
    product_name = serializers.CharField(source='product.name')
    product_price = serializers.DecimalField(source='product.price', max_digits=10, decimal_places=2)
    class Meta:
        model = OrderItem
        fields = (
            'product_id',
            'product_name',
            'quantity',
            'product_price'
        )


class OrderSerializer(serializers.ModelSerializer):

    # lấy tất cả record của orderItem
    items = OrderItemSerializer(many=True, read_only=True)
    # Tính tổng price
    total_price = serializers.SerializerMethodField(method_name='total')

    def total (self, obj):
        # lấy tất cả các item thuộc về order nhờ related_name='items'
        order_items = obj.items.all()
        #
        return sum(order_item.item_subtotal for order_item in order_items)

    class Meta:
        model = Order
        fields = (
            'order_id',
            'user',
            'create_at',
            'status',
            'items',
            'total_price'
        )
