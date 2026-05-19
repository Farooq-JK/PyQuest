from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Q
from django.shortcuts import render

from .models import Attempt, Badge, Level, UserBadge


def landing(request):
    return render(request, "landing.html")


@login_required
def dashboard(request):
    levels = Level.objects.filter(is_active=True)
    completed_ids = set(Attempt.objects.filter(user=request.user, success=True).values_list("level_id", flat=True))
    profile = request.user.profile
    return render(request, "learning/dashboard.html", {"levels": levels, "completed_ids": completed_ids, "profile": profile})


@login_required
def progress(request):
    attempts = Attempt.objects.filter(user=request.user).select_related("level")[:20]
    badges = UserBadge.objects.filter(user=request.user).select_related("badge")
    success_count = Attempt.objects.filter(user=request.user, success=True).values("level").distinct().count()
    return render(request, "learning/progress.html", {"attempts": attempts, "badges": badges, "success_count": success_count})


@login_required
@user_passes_test(lambda user: user.is_staff)
def teacher_view(request):
    levels = Level.objects.annotate(
        attempts_count=Count("attempt"),
        successes_count=Count("attempt", filter=Q(attempt__success=True)),
    )
    badges = Badge.objects.all()
    return render(request, "admin_view/teacher.html", {"levels": levels, "badges": badges})
