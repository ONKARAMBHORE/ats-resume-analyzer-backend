from analyzer.models import Analysis
from resumes.models import Resume
from jobs.models import Job


def get_dashboard_data(user):

    analyses = Analysis.objects.filter(
        user=user
    )

    resumes = Resume.objects.filter(
        user=user
    )

    jobs = Job.objects.filter(
        user=user,
        is_deleted=False
    )

    total_resumes = resumes.count()

    total_jobs = jobs.count()

    total_analyses = analyses.count()

    if total_analyses > 0:

        average_score = sum(
            analysis.resume_score
            for analysis in analyses
        ) / total_analyses

    else:

        average_score = 0

    highest_score = (
        max(
            [analysis.resume_score for analysis in analyses],
            default=0
        )
    )

    return {
        "total_resumes": total_resumes,
        "total_jobs": total_jobs,
        "total_analyses": total_analyses,
        "average_score": round(average_score, 2),
        "highest_score": round(highest_score, 2),
    }