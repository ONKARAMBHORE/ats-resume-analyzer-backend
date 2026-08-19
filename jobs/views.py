from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Job
from .serializers import JobSerializer
from .permissions import IsRecruiter

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from common.response import success_response

class JobCreateView(generics.CreateAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated, IsRecruiter]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return success_response("Job created successfully.", response.data)


class JobListView(generics.ListAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Job.objects.filter(user=self.request.user,is_deleted=False)
        search = self.request.GET.get("search")
        if search:
            queryset = queryset.filter(job_title__icontains=search
                                       ) | Job.objects.filter(company_name__icontains=search
                                    ) | Job.objects.filter(skills__icontains=search)
            
        return queryset.order_by("-created_at")


class JobDetailView(generics.RetrieveAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(user=self.request.user,is_deleted=False)


class JobUpdateView(generics.UpdateAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated, IsRecruiter]

    def get_queryset(self):
        return Job.objects.filter(user=self.request.user,is_deleted=False)


class JobDeleteView(APIView):

    permission_classes = [IsAuthenticated, IsRecruiter]
    def delete(self, request, pk):
        job = Job.objects.get(
            pk=pk,
            user=request.user,
            is_deleted=False
        )
        job.is_deleted = True
        job.save()
        return Response({"message": "Job deleted successfully."},
            status=status.HTTP_200_OK
        )
    
