import os

from .models import Resume
from .serializers import ResumeSerializer
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse
from common.response import success_response
from rest_framework.exceptions import ValidationError
from .utils import extract_pdf_text, extract_docx_text
from .parser import (
    extract_email,
    extract_phone,
    extract_skills,
    extract_education,
    extract_experience,
    extract_projects,
    extract_certifications,
)




# Resume Upload API
class ResumeUploadView(generics.CreateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # for custom response after successful creation of resume
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return success_response( "Resume uploaded successfully",response.data)

# Resume List API
class ResumeListView(generics.ListAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Resume.objects.filter(user=self.request.user)
        search = self.request.GET.get("seaarch")
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset.order_by("-uploaded_at")

        
# Resume Detail API
class ResumeDetailView(generics.RetrieveAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


# Resume Delete API

class ResumeDeleteView(generics.DestroyAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)



# Resume Update API
class ResumeUpdateView(generics.UpdateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


# Resume Download API
class ResumeDownloadView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk):
        resume = Resume.objects.get(pk=pk, user=request.user)
        # Add logic to handle the download, e.g. return a FileResponse with the resume file
        return FileResponse(resume.resume_file.open("rb"), as_attachment = True, filename = resume.resume.name.split("/")[-1])



# Get only the logged-in user's resumes and raise an error if none exist.
def get_queryset(self):

    queryset = Resume.objects.filter(user=self.request.user)

    if not queryset.exists():
        raise ValidationError("No resumes found.")

    return queryset





# code for Automatically extracting text from uploaded resumes (PDF and DOCX) 
# and storing it in the extracted_text field of the Resume model.


def perform_create(self, serializer):
    resume = serializer.save(user=self.request.user)
    # Extract text from the uploaded resume file
    path = resume.resume_file.path
    extension = os.path.splitext(path)[1].lower()

    if extension == ".pdf":
        text = extract_pdf_text(path)
    elif extension == ".docx":
        text = extract_docx_text(path)

    resume.extracted_text = text

    resume.email = extract_email(text)

    resume.phone = extract_phone(text)

    resume.skills = extract_skills(text)

    resume.education = extract_education(text)

    resume.experience = extract_experience(text)

    resume.projects = extract_projects(text)

    resume.certifications = extract_certifications(text)
    resume.save()
