from django.contrib import admin

from .models import AIHintLog, Attempt, Badge, Level, UserBadge


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ("title", "difficulty", "is_active")
    list_filter = ("is_active", "difficulty")
    search_fields = ("title", "objective", "expected_concepts")


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "level", "success", "command_count", "created_at")
    list_filter = ("success", "level")


admin.site.register(Badge)
admin.site.register(UserBadge)
admin.site.register(AIHintLog)
