from django.urls import path
from .views import SendOTPView, PhoneLoginVerifyView

urlpatterns = [
    path("v1/auth/login/phone/send-otp/", SendOTPView.as_view(), name="send-otp"),
    path("v1/auth/login/phone/verify/", PhoneLoginVerifyView.as_view(), name="verify-otp"),
]
