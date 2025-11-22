import re
from rest_framework import serializers


def normalize_phone(value: str):
    """
    Normalize phone number:
    - Remove all non-digit characters
    - Validate minimum 10 digits
    - Return last 10 digits
    """
    digits = re.sub(r"\D", "", value)

    if len(digits) < 10:
        raise serializers.ValidationError("Phone number must contain at least 10 digits.")

    return digits[-10:]


class ReportSpamInputSerializer(serializers.Serializer):
    phone_number = serializers.CharField(required=True)
    description = serializers.CharField(required=False, allow_blank=True)

    def validate_phone_number(self, value):
        return normalize_phone(value)



    
