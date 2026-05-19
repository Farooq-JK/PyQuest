from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    SKILL_CHOICES = [
        ("beginner", "Beginner"),
        ("improving", "Improving"),
        ("confident", "Confident"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    total_xp = models.PositiveIntegerField(default=0)
    current_level = models.PositiveIntegerField(default=1)
    skill_level = models.CharField(max_length=20, choices=SKILL_CHOICES, default="beginner")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} profile"
