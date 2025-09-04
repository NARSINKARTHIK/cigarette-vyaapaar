from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.utils import timezone
import uuid

class User(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        RETAILER = "RETAILER", "Retailer"

    role = models.CharField(
        max_length=20, choices=Roles.choices, default=Roles.RETAILER
    )
    phone = models.CharField(max_length=15, unique=True)
    shop_name = models.CharField(max_length=255, blank=True, null=True)
    shop_address = models.TextField(blank=True, null=True)
    gstin = models.CharField(max_length=15, blank=True, null=True)

    # Fix for reverse accessor conflicts
    groups = models.ManyToManyField(
        Group,
        related_name="custom_user_set",
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="custom_user_set",
        blank=True,
    )

    def __str__(self):
        return f"{self.username} ({self.role})"



class PhoneOTP(models.Model):
    phone = models.CharField(max_length=15, unique=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    session_id = models.UUIDField(default=uuid.uuid4, editable=False)

    def is_expired(self):
        return (timezone.now() - self.created_at).seconds > 300  # 5 mins expiry

    def __str__(self):
        return f"{self.phone} - {self.otp}"
