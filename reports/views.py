from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from analyzer.models import Analysis

from .models import Report
from .serializers import ReportSerializer
from rest_framework import generics


from django.http import FileResponse

from .services import generate_pdf_report



class CreateReportView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        analysis_id = request.data.get("analysis_id")

        if not analysis_id:
            return Response(
                {
                    "success": False,
                    "message": "analysis_id is required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            analysis = Analysis.objects.get(
                id=analysis_id,
                user=request.user
            )

        except Analysis.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Analysis not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        report, created = Report.objects.get_or_create(
            analysis=analysis,
            defaults={
                "user": request.user,
                "title": f"{analysis.resume.title} - ATS Report"
            }
        )

        serializer = ReportSerializer(report)

        return Response(
            {
                "success": True,
                "message": (
                    "Report created successfully."
                    if created
                    else "Report already exists."
                ),
                "data": serializer.data
            },
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            )
        )



#    report list view 

class ReportListView(generics.ListAPIView):

    serializer_class = ReportSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Report.objects.filter(
            user=self.request.user
        ).order_by("-created_at")



# report pdf view

class ReportPDFView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        try:

            report = Report.objects.get(
                id=pk,
                user=request.user
            )

        except Report.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Report not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        pdf_file = generate_pdf_report(
            report.analysis
        )

        filename = (
            f"ATS_Report_{report.id}.pdf"
        )

        return FileResponse(
            pdf_file,
            as_attachment=True,
            filename=filename,
            content_type="application/pdf"
        )

# delete view

class ReportDeleteView(generics.DestroyAPIView):

    serializer_class = ReportSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Report.objects.filter(
            user=self.request.user
        )