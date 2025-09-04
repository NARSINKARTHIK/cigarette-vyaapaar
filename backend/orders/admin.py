from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "retailer", "status", "payment_status", "grand_total", "created_at")
    list_filter = ("status", "payment_status", "payment_mode")
    search_fields = ("retailer__username", "id")
    inlines = [OrderItemInline]

