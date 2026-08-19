from rest_framework import serializers
from .models import Analysis


class AnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Analysis
        fields = "__all__"
        read_only_fields = [
            "user",
            "matched_keywords",
            "missing_keywords",
            "matched_skills",
            "missing_skills",
            "keyword_match_percentage",
            "skill_match_percentage",
            "match_percentage",
            "resume_score",
            "skills_score",
            "experience_score",
            "education_score",
            "score_category",
            "created_at",
        ]