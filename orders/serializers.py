from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

class OrderItemReadSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name')
    price = serializers.DecimalField(source = 'product.price', max_digits=8, decimal_places=2)

    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'price', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemCreateSerializer(many=True, write_only=True)
    items_details = OrderItemReadSerializer(
        many=True,
        read_only=True,
        source='items'
    )

    class Meta:
        model = Order
        fields = [
            'id',
            'status',
            'created_at',
            'items',
            'items_details',
            'total_price'
        ]
        read_only_fields = ['status', 'created_at', 'total_price']


    def create(self, validated_data):
        items_data = validated_data.pop('items')   # wyciągamy items
        user = self.context['request'].user

        order = Order.objects.create(user=user)  # tworzymy zamówienie

        # tworzymy OrderItem dla każdego itema
        total = 0
        for item in items_data:
            product = item['product']
            quantity = item['quantity']

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity
            )

            total += product.price * quantity

        order.total_price = total
        order.save()

        return order
    
class OrderStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status']