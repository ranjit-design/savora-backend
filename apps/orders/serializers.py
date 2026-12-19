from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'item_name', 'item_price', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, required=False)

    class Meta:
        model = Order
        fields = [
            'id', 'restaurant', 'customer', 'customer_name', 'customer_phone', 
            'customer_email', 'delivery_location', 'table_number', 'special_instructions', 
            'status', 'total_amount', 'items', 'created_at'
        ]
        read_only_fields = ['status', 'total_amount']

    def create(self, validated_data):
        validated_data.pop('items', None)
        items_data = self.initial_data.get('items', [])
        order = Order.objects.create(**validated_data)
        total = 0
        for item_data in items_data:
            item = OrderItem.objects.create(
                order=order,
                item_name=item_data['item_name'],
                item_price=item_data['item_price'],
                quantity=item_data.get('quantity', 1)
            )
            total += float(item.item_price) * item.quantity
        order.total_amount = total
        order.save()
        return order

class OrderStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status']

    def validate_status(self, value):
        valid_statuses = ['PENDING', 'PREPARING', 'READY', 'COMPLETED', 'CANCELLED']
        if value not in valid_statuses:
            raise serializers.ValidationError(f"Status must be one of {valid_statuses}")
        return value

    def validate(self, data):
        if self.instance and self.instance.status in ['COMPLETED', 'CANCELLED']:
            raise serializers.ValidationError("Cannot update a completed or cancelled order.")
        return data

    def to_representation(self, instance):
        # Return the full order data after update
        return OrderSerializer(instance).data
