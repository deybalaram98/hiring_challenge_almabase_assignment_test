from django.db import models
from app.mixins import TimeStampModelMixin
import uuid
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

from django.db import models
from app.mixins import TimeStampModelMixin
import uuid
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager


class CustomUserManager(BaseUserManager):
    """
    Custom manager for User model.
    Supports create_user() and create_superuser().
    """

    def create_user(self, phone_number, password=None, first_name="", last_name="", email=None, **extra_fields):
        if not phone_number:
            raise ValueError("Users must have a phone number")

        user = self.model(
            phone_number=phone_number,
            first_name=first_name,
            last_name=last_name,
            email=email,
            **extra_fields
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, password, first_name="Admin", last_name="", email=None):
        user = self.create_user(
            phone_number=phone_number,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(TimeStampModelMixin, AbstractBaseUser):
    """
    Custom user model using phone_number instead of username.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, blank=True, null=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField(max_length=10, unique=True)

    # Required by Django
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['first_name']  # when creating superusers via CLI

    objects = CustomUserManager()

    def __str__(self):
        return self.phone_number

    def get_full_name(self):
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name
