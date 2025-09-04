from django.urls import path, include
from rest_framework.routers import DefaultRouter
from orders.views import OrderViewSet
from .views import OrderCreateAPIView

router = DefaultRouter()
router.register(r"orders", OrderViewSet, basename="orders")

urlpatterns = [
    path("api/", include(router.urls)),
    path('', OrderCreateAPIView.as_view(), name='order-create'),
]

