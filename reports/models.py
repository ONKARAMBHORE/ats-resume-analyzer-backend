from django.db import models
from django.conf import settings

from analyzer.models import Analysis


class Report(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    analysis = models.OneToOneField(
        Analysis,
        on_delete=models.CASCADE,
        related_name="report"
    )

    title = models.CharField(
        max_length=255,
        default="ATS Resume Report"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title