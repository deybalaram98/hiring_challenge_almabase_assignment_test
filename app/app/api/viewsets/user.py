from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction
from django.utils import timezone

from app.serializers.input.user import CreateUserInputSerializer, LoginUserInputSerializer
from app.serializers.output.user import UserOutputSerializer
from app.models.user import User


class CreateUser(APIView):
    """
    POST /api/user/signup
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CreateUserInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            user = User.objects.create_user(
                first_name=serializer.validated_data.get("first_name"),
                last_name=serializer.validated_data.get("last_name", ""),
                email=serializer.validated_data.get("email"),
                phone_number=serializer.validated_data.get("phone_number"),
                password=serializer.validated_data.get("password"),
            )

        refresh = RefreshToken.for_user(user)
        data = {
            "user": UserOutputSerializer(user).data,
            "access_token": str(refresh.access_token),
            "refresh_token": str(refresh),
        }
        return Response(data, status=201)


class LoginUser(APIView):
    """
    POST /api/user/login

    Rules:
    - If phone_number exists → verify password (200)
    - If phone_number does NOT exist → auto-create new user (201)
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginUserInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        phone = serializer.validated_data["phone_number"]
        password = serializer.validated_data["password"]

        try:
            # User exists → verify password
            user = User.objects.get(phone_number=phone)

            if not user.check_password(password):
                return Response({"error": "Incorrect password"}, status=400)

            user.last_login = timezone.now()
            user.save()
            created = False

        except User.DoesNotExist:
            # Assignment rule: auto-create
            user = User.objects.create_user(
                first_name=phone,  # placeholder because no name provided
                last_name="",
                email=None,
                phone_number=phone,
                password=password,
            )
            created = True

        refresh = RefreshToken.for_user(user)
        data = {
            "user": UserOutputSerializer(user).data,
            "access_token": str(refresh.access_token),
            "refresh_token": str(refresh),
            "created": created,
        }

        return Response(data, status=201 if created else 200)
