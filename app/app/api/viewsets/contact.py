from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.db import transaction

from app.serializers.input.contact import CreateContactInputSerializer
from app.serializers.output.contact import ContactOutputSerializer
from app.models.contact import Contact


class CreateContact(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    input_serializer_class = CreateContactInputSerializer
    output_serializer_class = ContactOutputSerializer

    def post(self, request):
        input_serializer = self.input_serializer_class(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        data = input_serializer.validated_data
        user = request.user

        # prevent duplicate contact
        if Contact.objects.filter(created_by=user, phone_number=data["phone_number"]).exists():
            return Response(
                {"error": "Contact with this phone already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            contact = Contact.objects.create(
                name=data["name"],
                phone_number=data["phone_number"],
                email=data.get("email"),
                created_by=user
            )

        return Response(
            self.output_serializer_class(contact).data,
            status=status.HTTP_201_CREATED
        )
