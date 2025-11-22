# app/api/viewsets/scam.py
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.db import transaction, IntegrityError

from app.models.scam import ScamRecord
from app.serializers.input.scam import ReportSpamInputSerializer
from app.serializers.output.scam import ScamRecordOutputSerializer


class ReportSpam(APIView):
    """
    POST /api/spam/
    Authenticated users report a phone number as spam.
    - Uses input serializer for normalization/validation.
    - Prevents duplicate reports from same user.
    - Handles race conditions (IntegrityError) gracefully.
    """
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]

    def post(self, request):
        serializer = ReportSpamInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        phone = data["phone_number"]       # already normalized by serializer
        description = data.get("description", "")
        user = request.user

        # Quick duplicate check to short-circuit
        if ScamRecord.objects.filter(reported_by=user, phone_number=phone).exists():
            return Response(
                {"error": "You have already reported this number as spam."},
                status=status.HTTP_409_CONFLICT
            )

        try:
            with transaction.atomic():
                scam = ScamRecord.objects.create(
                    phone_number=phone,
                    description=description,
                    reported_by=user,
                    created_by=user,
                    updated_by=user
                )

        except IntegrityError:
            # In case two requests race and violate unique constraint,
            # return a friendly response instead of 500.
            return Response(
                {"error": "You have already reported this number as spam."},
                status=status.HTTP_409_CONFLICT
            )

        out = ScamRecordOutputSerializer(scam)
        return Response(out.data, status=status.HTTP_201_CREATED)
