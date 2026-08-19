from django.db import models

from django.conf import settings
from resumes.models import Resume
from jobs.models import Job

class Analysis(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name="analysis")

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name = "analyses")
    job = models.ForeignKey(Job, on_delete = models.CASCADE, related_name = "analyses")
    match_keywords = models.JSONField(default=list)
    missing_keywords = models.JSONField(default=list)
    matched_skills = models.JSONField(default=list)
    missing_skills = models.JSONField(default=list)

    keyword_match_percentage = models.FloatField(default=0)
    skill_match_percentage = models.FloatField(default=0)
    match_percentage = models.FloatField(default = 0)
    resume_score = models.FloatField(default = 0)
    created_at = models.DateTimeField(auto_now_add=True)

    skills_score = models.FloatField(default=0)
    experience_score = models.FloatField(default=0)
    education_score = models.FloatField(default=0)
    score_category = models.CharField(max_length=20,default="Poor")

    def __str__(self):
        return f"{self.resume.title} - {self.job.job_title}"


