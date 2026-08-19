from rest_framework import serializers
from .models import Job

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = "__all__"
        read_only_fields = ["user", "created_at", "updated_at",]


# Custom validation for job title, skills, and description

    def validate_job_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Job title is too short.")
        return value

    def validate_skills(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError("Skills are required.")
        return value

    def validate_description(self, value):
        if len(value.strip()) < 50:
            raise serializers.ValidationError("Description should contain at least 50 characters.")
        return value