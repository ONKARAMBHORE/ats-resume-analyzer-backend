from django.db import models

from config import settings

# Resume model to store user resumes

class Resume(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="resumes")

    title = models.CharField(max_length = 255)
    resume_file = models.FileField(upload_to = "resume/")

    # Store extracted resume text for ATS analysis
    extracted_text = models.TextField(blank = True, null = True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now = True)

# Additional fields to store extracted information from the resume
    email = models.EmailField(blank=True,null=True)
    phone = models.CharField(max_length=20,blank=True,null=True)
    skills = models.JSONField(default=list,blank=True)
    education = models.JSONField(default=list,blank=True)
    experience = models.JSONField(default=list,blank=True)
    projects = models.JSONField(default=list,blank=True)
    certifications = models.JSONField(default=list,blank=True)

    def __str__(self):
        return self.title