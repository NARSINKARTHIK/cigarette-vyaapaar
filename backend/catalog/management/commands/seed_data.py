import random
from django.core.management.base import BaseCommand
from accounts.models import User
from catalog.models import Product, Inventory


class Command(BaseCommand):
    help = "Seed database with sample products, demo retailer, and inventory"

    def handle(self, *args, **kwargs):
        # Create demo retailer if not exists
        retailer, created = User.objects.get_or_create(
            username="retailer1",
            defaults={
                "phone_number": "9999999999",
                "role": User.Roles.RETAILER,
                "shop_name": "Retailer Shop 1",
            },
        )
        if created:
            retailer.set_password("retailerpass123")
            retailer.save()
            self.stdout.write(self.style.SUCCESS("Demo retailer created."))
        else:
            self.stdout.write(self.style.WARNING("Demo retailer already exists."))

        # Create sample products if not exists
        if Product.objects.count() == 0:
            for i in range(1, 11):
                Product.objects.create(
                    name=f"Sample Product {i}",
                    brand="Brand A",
                    mrp=100 + i,
                    distributor_price=80 + i,
                    stock_qty=100,
                    active=True,
                )
            self.stdout.write(self.style.SUCCESS("Sample products created."))
        else:
            self.stdout.write(self.style.WARNING("Products already exist."))

        # Assign inventory to retailer
        products = Product.objects.all()
        for product in products:
            inv, created = Inventory.objects.get_or_create(
                retailer=retailer,
                product=product,
                defaults={
                    "stock": random.randint(10, 50),
                    "price": product.distributor_price,
                },
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Inventory added: {product.name} → stock {inv.stock}"
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"Inventory already exists for {product.name}"
                    )
                )
