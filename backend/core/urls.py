# core/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("accounts.urls")),  # 👈 include accounts urls
    path('api/v1/auth/login/phone/', include('accounts.urls')),  # existing
    path('api/v1/orders/', include('orders.urls')),  # new
]
