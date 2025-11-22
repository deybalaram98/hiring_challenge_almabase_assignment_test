from rest_framework import serializers
from app.models.contact import Contact
from app.models.scam import ScamRecord

class ContactOutputSerializer(serializers.ModelSerializer):
    spammed_by_count = serializers.SerializerMethodField()

    class Meta:
        model = Contact
        fields = (
            'id',
            'name',
            'phone_number',
            'email',
            'spammed_by_count',
        )

    def get_spammed_by_count(self, obj):
        return ScamRecord.objects.filter(phone_number=obj.phone_number).count()
