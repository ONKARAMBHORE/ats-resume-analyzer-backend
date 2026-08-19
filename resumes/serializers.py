from rest_framework import serializers
from .models import Resume
ALLOWED_EXTENSIONS = [".pdf", ".docx"]
MAX_FILE_SIZE = 5 * 1024 * 1024 # 5 MB

class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume
        fields = "__all__"
        read_only_fields = ["user", "uploaded_at", "updated_at"]


    # Custom validation for file type and size
    def validate_resume_file(self, value):
        # validate file extention
        extension = value.name[value.name.rfind("."):].lower() # get the file extension and convert it to lower case

        if extension not in ALLOWED_EXTENSIONS:
            raise serializers.ValidationError("Only PDF and DOCX files are allowed.")

        # validate file size
        if value.size > MAX_FILE_SIZE:
            raise serializers.ValidationError("Maximum file size is 5 MB.")
        return value



# Return extracted text in API response

class Meta:
    model = Resume
    fields = "__all__"
    read_only_fields = [
        "user",
        "uploaded_at",
        "updated_at",
        "extracted_text",
        "email",
        "phone",
        "skills",
        "education",
        "experience",
        "projects",
        "certifications",
    ]
