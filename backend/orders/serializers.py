from rest_framework import serializers
from .models import Order, OrderItem
from catalog.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    brand = serializers.CharField(source="product.brand", read_only=True)
    tax_rate = serializers.DecimalField(source="product.tax_rate", max_digits=5, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "product", "product_name", "brand", "qty", "unit_price", "tax_rate", "tax_amount", "line_total"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    retailer = serializers.StringRelatedField(read_only=True)  # show username/phone instead of ID

    class Meta:
        model = Order
        fields = [
            "id",
            "retailer",
            "status",
            "payment_status",
            "payment_mode",
            "subtotal",
            "tax_total",
            "grand_total",
            "delivery_slot",
            "notes",
            "created_at",
            "updated_at",
            "items",
        ]
        read_only_fields = [
            "retailer",
            "subtotal",
            "tax_total",
            "grand_total",
            "created_at",
            "updated_at",
            "status",
            "payment_status",
        ]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        retailer = self.context["request"].user

        order = Order.objects.create(retailer=retailer, **validated_data)

        for item in items_data:
            product = item["product"]
            qty = item["qty"]
            unit_price = product.distributor_price  # snapshot current distributor price

            OrderItem.objects.create(
                order=order,
                product=product,
                qty=qty,
                unit_price=unit_price,
            )

        order.calculate_totals()
        order.save(update_fields=["subtotal", "tax_total", "grand_total"])
        return order

