from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from ai_tutor.service import AITutorService
from learning.models import AIHintLog, Attempt, Badge, Level, UserBadge

from .engine import simulate_level
from .parser import CommandParseError, parse_commands


def award_progress(user, level, command_count):
    profile = user.profile
    base_xp = 50
    bonus_xp = 20 if command_count <= level.grid_json.get("ideal_commands", 999) else 0
    gained_xp = base_xp + bonus_xp
    profile.total_xp += gained_xp
    profile.current_level = max(profile.current_level, level.difficulty + 1)
    if profile.total_xp >= 250:
        profile.skill_level = "confident"
    elif profile.total_xp >= 100:
        profile.skill_level = "improving"
    profile.save()

    for badge_name, description, icon in [
        ("First Quest", "Completed your first CodeQuest level.", "sparkles"),
        ("Efficient Coder", "Solved a level using a compact command sequence.", "zap"),
    ]:
        if badge_name == "Efficient Coder" and not bonus_xp:
            continue
        badge, _ = Badge.objects.get_or_create(name=badge_name, defaults={"description": description, "icon": icon})
        UserBadge.objects.get_or_create(user=user, badge=badge)
    return gained_xp, bonus_xp


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def run_code_api(request, level_id):
    level = Level.objects.get(id=level_id, is_active=True)
    code = request.data.get("code", "")
    try:
        commands = parse_commands(code)
    except CommandParseError as exc:
        Attempt.objects.create(user=request.user, level=level, submitted_code=code, success=False, error_message=str(exc), command_count=0)
        return Response({"success": False, "error": str(exc), "actions": []}, status=400)

    success, message, actions = simulate_level(level.grid_json, commands)
    Attempt.objects.create(
        user=request.user,
        level=level,
        submitted_code=code,
        success=success,
        error_message="" if success else message,
        command_count=len(commands),
    )
    xp = bonus_xp = 0
    if success:
        xp, bonus_xp = award_progress(request.user, level, len(commands))
    return Response({"success": success, "message": message, "actions": actions, "xp": xp, "bonus_xp": bonus_xp, "command_count": len(commands)})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def hint_api(request, level_id):
    level = Level.objects.get(id=level_id, is_active=True)
    code = request.data.get("code", "")
    last_error = request.data.get("error", "")
    service = AITutorService()
    response = service.get_hint(
        user_code=code,
        level_objective=level.objective,
        error_message=last_error,
        user_progress={
            "xp": request.user.profile.total_xp,
            "failures_on_level": Attempt.objects.filter(user=request.user, level=level, success=False).count(),
            "skill_level": request.user.profile.skill_level,
        },
    )
    AIHintLog.objects.create(user=request.user, level=level, prompt=code or level.objective, response=response["hint"])
    return Response(response)
