from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
import random
import datetime
from django.utils import timezone
from .models import PhoneOTP

User = get_user_model()



class PhoneLoginVerifyView(APIView):
    def post(self, request):
        phone = request.data.get("phone")
        otp = request.data.get("otp")

        if not phone or not otp:
            return Response({"error": "Phone and OTP are required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            phone_otp = PhoneOTP.objects.get(phone=phone)
        except PhoneOTP.DoesNotExist:
            return Response({"error": "OTP not requested for this phone"}, status=status.HTTP_400_BAD_REQUEST)

        # Check expiry
        if phone_otp.is_expired():
            phone_otp.delete()   # 👈 cleanup here
            return Response({"error": "OTP expired"}, status=status.HTTP_400_BAD_REQUEST)

        # Check OTP
        if phone_otp.otp != otp:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

        # Get or create user
        user, created = User.objects.get_or_create(phone=phone, defaults={"username": phone})

        # Generate JWT
        refresh = RefreshToken.for_user(user)
        # inside verify view, after fetching phone_otp:

        # Delete OTP after success
        phone_otp.delete()

        return Response(
            {
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "user": {"id": user.id, "phone": user.phone},
            },
            status=status.HTTP_200_OK,
        )



class SendOTPView(APIView):
    def post(self, request):
        phone = request.data.get("phone")
        if not phone:
            return Response({"error": "Phone number is required"}, status=status.HTTP_400_BAD_REQUEST)

        phone_otp, created = PhoneOTP.objects.get_or_create(phone=phone)

        if not created and (timezone.now() - phone_otp.created_at).seconds < 60:
            return Response({"error": "Please wait before requesting another OTP"}, status=status.HTTP_429_TOO_MANY_REQUESTS)

        # Generate new OTP
        otp = str(random.randint(100000, 999999))
        phone_otp.otp = otp
        phone_otp.created_at = timezone.now()
        phone_otp.save()

        return Response({"message": "OTP sent successfully", "otp": otp}, status=status.HTTP_200_OK)


