from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q

from app.models.user import User
from app.models.contact import Contact
from app.models.scam import ScamRecord
from app.serializers.output.search import (
    SearchOutputSerializer,
    SearchDetailsUserOutputSerializer
)
from app.serializers.output.contact import ContactOutputSerializer


# Normalize phone number (handles +91, spaces, hyphens)
def normalize_phone(value: str):
    digits = ''.join(filter(str.isdigit, value))
    return digits[-10:] if len(digits) >= 10 else digits


def is_phone_query(q: str):
    return q and q[0].isdigit()


class SearchView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        query = request.query_params.get("q", "").strip()

        if not query:
            return Response({"error": "Search query is required."}, status=400)

        results = []

        # ---------------------------------------
        # PHONE NUMBER SEARCH
        # ---------------------------------------
        if is_phone_query(query):
            phone = normalize_phone(query)

            # Exact match in Users
            users = User.objects.filter(phone_number=phone)
            if users.exists():
                results = list(users)

            else:
                # Exact match in Contacts
                contacts = Contact.objects.filter(phone_number=phone)
                results = list(contacts)

        # ---------------------------------------
        # NAME / TEXT SEARCH
        # ---------------------------------------
        else:
            user_matches = User.objects.filter(
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query)
            )

            # your Contact model has only "name"
            contact_matches = Contact.objects.filter(
                name__icontains=query
            )

            results = list(user_matches) + list(contact_matches)

        serializer = SearchOutputSerializer(results, many=True)
        return Response(serializer.data, status=200)


class SearchDetailsView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, id):

        # Try user first
        try:
            user = User.objects.get(id=id)
            data = SearchDetailsUserOutputSerializer(user).data
            return Response(data, status=200)
        except User.DoesNotExist:
            pass

        # Try Contact
        try:
            contact = Contact.objects.get(id=id)
            data = ContactOutputSerializer(contact).data
            return Response(data, status=200)
        except Contact.DoesNotExist:
            return Response(
                {"error": "Record not found"},
                status=404
            )
