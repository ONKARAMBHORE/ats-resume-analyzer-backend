from django.urls import path

from .views import (
    DashboardView,
    RecentAnalysesView,
    RecentResumesView,
    RecentJobsView,
    ScoreSummaryView,
)


urlpatterns = [

    path(
        "",
        DashboardView.as_view()
    ),

    path(
        "recent-analyses/",
        RecentAnalysesView.as_view()
    ),

    path(
        "recent-resumes/",
        RecentResumesView.as_view()
    ),

    path(
        "recent-jobs/",
        RecentJobsView.as_view()
    ),

    path(
        "score-summary/",
        ScoreSummaryView.as_view()
    ),

]