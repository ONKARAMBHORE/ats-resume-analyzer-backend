from django.urls import path

from .views import AnalyzeResumeView
from .views import (
    AnalyzeResumeView,
    AnalysisListView,
    AnalysisDetailView,
    AnalysisDeleteView,
)

urlpatterns = [
    path("analyze/", AnalyzeResumeView.as_view()),

    path(
        "",
        AnalysisListView.as_view()
    ),

    path(
        "<int:pk>/",
        AnalysisDetailView.as_view()
    ),

    path(
        "delete/<int:pk>/",
        AnalysisDeleteView.as_view()
    ),
]