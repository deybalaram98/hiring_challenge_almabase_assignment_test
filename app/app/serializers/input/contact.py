from rest_framework import serializers

class CreateContactInputSerializer(serializers.Serializer):
    name = serializers.CharField(required=True, max_length=100)
    phone_number = serializers.CharField(required=True, max_length=15)
    email = serializers.EmailField(required=False, allow_null=True, allow_blank=True)
