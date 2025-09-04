from django.contrib import admin
from .models import Product, Inventory


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "mrp", "distributor_price", "stock_qty", "active")
    search_fields = ("name", "brand")
    list_filter = ("active", "brand")


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ("retailer", "product", "stock", "price")
    list_filter = ("retailer", "product")
