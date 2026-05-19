from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from learning.models import AIHintLog


@login_required
def tutor_page(request):
    hints = AIHintLog.objects.filter(user=request.user).select_related("level")[:10]
    return render(request, "ai_tutor/tutor.html", {"hints": hints})
