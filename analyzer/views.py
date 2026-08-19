from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status, generics

from resumes.models import Resume
from jobs.models import Job

from .models import Analysis
from .serializers import AnalysisSerializer

from .services import (
    keyword_matching,
    extract_job_skills,
    skill_matching,
    calculate_ats_score,
    get_score_category,
    calculate_section_score,
)


class AnalyzeResumeView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        #   Get Resume and Job IDs

        resume_id = request.data.get("resume_id")
        job_id = request.data.get("job_id")

        if not resume_id or not job_id:

            return Response(
                {
                    "success": False,
                    "message": "resume_id and job_id are required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        #   Get Resume

        try:

            resume = Resume.objects.get(
                id=resume_id,
                user=request.user
            )

        except Resume.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Resume not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        #   Get Job

        try:

            job = Job.objects.get(
                id=job_id,
                is_deleted=False
            )

        except Job.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Job not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        #   Prevent Duplicate Analysis

        existing_analysis = Analysis.objects.filter(
            user=request.user,
            resume=resume,
            job=job
        ).first()

        if existing_analysis:

            return Response(
                {
                    "success": False,
                    "message": "This resume has already been analyzed for this job.",
                    "analysis_id": existing_analysis.id
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        #   Prepare Resume and Job Text

        resume_text = resume.extracted_text or ""

        job_text = (
            job.job_title
            + " "
            + job.description
            + " "
            + job.skills
        )

        #   Keyword Matching

        keyword_result = keyword_matching(
            resume_text,
            job_text
        )

        #   Extract Job Skills

        job_skills = extract_job_skills(
            job.skills
        )

        #   Skill Matching

        skill_result = skill_matching(
            resume.skills,
            job_skills
        )

        #   Calculate ATS Score

        ats_score = calculate_ats_score(
            keyword_result["percentage"],
            skill_result["percentage"]
        )

        #   Calculate Section Scores

        skills_score = skill_result["percentage"]

        experience_keywords = [
            "experience",
            "developer",
            "internship",
            "intern",
            "years",
            "backend",
            "software"
        ]

        education_keywords = [
            "b.tech",
            "b.e",
            "m.tech",
            "mca",
            "bca",
            "degree",
            "engineering",
            "computer science"
        ]

        experience_score = calculate_section_score(
            resume_text,
            job_text,
            experience_keywords
        )

        education_score = calculate_section_score(
            resume_text,
            job_text,
            education_keywords
        )

        score_category = get_score_category(
            ats_score
        )

        #   Save Analysis + Section Scores

        analysis = Analysis.objects.create(

            user=request.user,

            resume=resume,

            job=job,

            matched_keywords=keyword_result["matched"],

            missing_keywords=keyword_result["missing"],

            matched_skills=skill_result["matched"],

            missing_skills=skill_result["missing"],

            keyword_match_percentage=keyword_result["percentage"],

            skill_match_percentage=skill_result["percentage"],

            match_percentage=ats_score,

            resume_score=ats_score,

            skills_score=skills_score,

            experience_score=experience_score,

            education_score=education_score,

            score_category=score_category,
        )

        #   Serialize Analysis

        serializer = AnalysisSerializer(analysis)

        return Response(
            {
                "success": True,
                "message": "Resume analyzed successfully.",
                "data": serializer.data
            },
            status=status.HTTP_20_CREATED
        )


#   Analysis History

class AnalysisListView(generics.ListAPIView):

    serializer_class = AnalysisSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Analysis.objects.filter(
            user=self.request.user
        ).order_by("-created_at")


#  20: Analysis Detail

class AnalysisDetailView(generics.RetrieveAPIView):

    serializer_class = AnalysisSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Analysis.objects.filter(
            user=self.request.user
        )


#  2 Delete Analysis

class AnalysisDeleteView(generics.DestroyAPIView):

    serializer_class = AnalysisSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Analysis.objects.filter(
            user=self.request.user
        )