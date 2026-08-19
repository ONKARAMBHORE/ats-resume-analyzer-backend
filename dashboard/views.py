from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .services import get_dashboard_data
from .serializers import DashboardSerializer


from analyzer.models import Analysis
from analyzer.serializers import AnalysisSerializer


from resumes.models import Resume
from resumes.serializers import ResumeSerializer

from jobs.models import Job
from jobs.serializers import JobSerializer

# dashbord api
class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        data = get_dashboard_data(
            request.user
        )

        serializer = DashboardSerializer(data)

        return Response({
            "success": True,
            "message": "Dashboard data fetched successfully.",
            "data": serializer.data
        })
    



# recent analyses apis

class RecentAnalysesView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        analyses = Analysis.objects.filter(
            user=request.user
        ).order_by("-created_at")[:5]

        serializer = AnalysisSerializer(
            analyses,
            many=True
        )

        return Response({
            "success": True,
            "message": "Recent analyses fetched successfully.",
            "data": serializer.data
        })
    


# recent resume api

class RecentResumesView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        resumes = Resume.objects.filter(
            user=request.user
        ).order_by("-uploaded_at")[:5]

        serializer = ResumeSerializer(
            resumes,
            many=True
        )

        return Response({
            "success": True,
            "message": "Recent resumes fetched successfully.",
            "data": serializer.data
        })



# recent job apis

class RecentJobsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        jobs = Job.objects.filter(
            user=request.user,
            is_deleted=False
        ).order_by("-created_at")[:5]

        serializer = JobSerializer(
            jobs,
            many=True
        )

        return Response({
            "success": True,
            "message": "Recent jobs fetched successfully.",
            "data": serializer.data
        })




# score summary 

class ScoreSummaryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        analyses = Analysis.objects.filter(
            user=request.user
        )

        excellent = analyses.filter(
            resume_score__gte=80
        ).count()

        good = analyses.filter(
            resume_score__gte=65,
            resume_score__lt=80
        ).count()

        average = analyses.filter(
            resume_score__gte=50,
            resume_score__lt=65
        ).count()

        poor = analyses.filter(
            resume_score__lt=50
        ).count()

        return Response({
            "success": True,
            "message": "Score summary fetched successfully.",
            "data": {
                "excellent": excellent,
                "good": good,
                "average": average,
                "poor": poor
            }
        })