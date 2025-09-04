import random

# In production → integrate Firebase
# For development → fixed OTP = 123456
DEV_OTP = "123456"


def send_otp(phone_number: str) -> str:
    """
    In production: trigger Firebase OTP SMS.
    For now: return fixed DEV_OTP.
    """
    print(f"[DEV] Sending OTP {DEV_OTP} to {phone_number}")
    return DEV_OTP


def verify_otp(phone_number: str, otp: str) -> bool:
    """
    In production: validate Firebase token.
    For now: just check if OTP == DEV_OTP.
    """
    return otp == DEV_OTP
