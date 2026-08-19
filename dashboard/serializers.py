from rest_framework import serializers


class DashboardSerializer(serializers.Serializer):

    total_resumes = serializers.IntegerField()

    total_jobs = serializers.IntegerField()

    total_analyses = serializers.IntegerField()

    average_score = serializers.FloatField()

    highest_score = serializers.FloatField()