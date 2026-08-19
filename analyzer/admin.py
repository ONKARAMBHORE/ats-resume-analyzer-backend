from django.contrib import admin
from .models import Analysis

@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):

    list_display = ("id", "resume", "job", "match_percentage", "resume_score", "created_at",)
    list_filter = ("created_at",)