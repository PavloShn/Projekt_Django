from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'created_at', 'items', 'total_price']
        read_only_fields = ['user', 'status', 'created_at', 'total_price']

    def create(self, validated_data):
        items_data = validated_data.pop('items')   # wyciągamy items
        order = Order.objects.create(**validated_data)  # tworzymy zamówienie

        # tworzymy OrderItem dla każdego itema
        total = 0
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
            total += item_data['price'] * item_data['quantity']

        order.total_price = total
        order.save()

        return order
    
class OrderStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status']