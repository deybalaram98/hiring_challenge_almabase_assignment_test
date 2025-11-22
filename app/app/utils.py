# app/utils.py

from rest_framework_simplejwt.tokens import RefreshToken
import phonenumbers
from phonenumbers import NumberParseException


def get_tokens_for_user(user):
    """
    Return JWT access & refresh tokens for the user.
    """
    refresh = RefreshToken.for_user(user)

    return {
        "access": str(refresh.access_token),
        "refresh": str(refresh),
    }


def normalize_phone(phone):
    """
    Normalize phone numbers into international E.164 format.
    If no country code is provided, use India (+91) as default.
    """

    phone = str(phone).strip()

    # If user gives 10-digit number like "9876543210"
    if len(phone) == 10 and phone.isdigit():
        phone = "+91" + phone

    try:
        parsed = phonenumbers.parse(phone, None)

        if not phonenumbers.is_valid_number(parsed):
            raise NumberParseException(1, "Invalid phone number")

        return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)

    except NumberParseException:
        # Keep original so that API can show validation error later
        return None
