from django.db import models
import uuid
from app.mixins import TimeStampModelMixin
from app.models.user import User

class Contact(TimeStampModelMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="contacts"
    )

    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="updated_contacts",
        null=True
    )

    def get_full_name(self):
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name

    def __str__(self):
        return f"{self.get_full_name()} ({self.phone_number})"
