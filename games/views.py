from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from learning.models import Level


@login_required
def level_page(request, level_id):
    level = get_object_or_404(Level, id=level_id, is_active=True)
    return render(request, "games/level.html", {"level": level})
