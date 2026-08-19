from django.urls import path
from .views import ResumeDownloadView, ResumeUploadView, ResumeListView, ResumeDetailView, ResumeDeleteView, ResumeUpdateView


urlpatterns = [
    path("upload/", ResumeUploadView.as_view()),
    path("", ResumeListView.as_view()),
    path("<int:pk>/", ResumeDetailView.as_view()),
    path("delete/<int:pk>/", ResumeDeleteView.as_view()),
    path("update/<int:pk>/", ResumeUpdateView.as_view()),
    path("download/<int:pk>/", ResumeDownloadView.as_view()),
]