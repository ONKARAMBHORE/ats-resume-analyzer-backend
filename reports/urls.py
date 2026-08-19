from django.urls import path

from .views import (
    CreateReportView,
    ReportListView,
    ReportPDFView,
    ReportDeleteView,
)


urlpatterns = [

    path(
        "create/",
        CreateReportView.as_view()
    ),

    path(
        "",
        ReportListView.as_view()
    ),

    path(
        "<int:pk>/pdf/",
        ReportPDFView.as_view()
    ),

    path(
        "<int:pk>/delete/",
        ReportDeleteView.as_view()
    ),

]