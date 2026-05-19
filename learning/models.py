from django.contrib.auth.models import User
from django.db import models


class Level(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    difficulty = models.PositiveIntegerField(default=1)
    grid_json = models.JSONField()
    objective = models.TextField()
    expected_concepts = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["difficulty", "id"]

    def __str__(self):
        return self.title


class Attempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    submitted_code = models.TextField()
    success = models.BooleanField(default=False)
    error_message = models.TextField(blank=True)
    command_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class Badge(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=30, default="star")

    def __str__(self):
        return self.name


class UserBadge(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE)
    awarded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "badge")


class AIHintLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    prompt = models.TextField()
    response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
