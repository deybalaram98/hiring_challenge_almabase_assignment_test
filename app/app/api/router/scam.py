from django.urls import path
from app.api.viewsets.scam import ReportSpam

urlpatterns = [
    path('spam/', ReportSpam.as_view(), name='spam-create'),
]
