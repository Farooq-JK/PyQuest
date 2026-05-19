from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from learning.models import Attempt, Level


class RunCodeApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="learner", password="pass12345")
        self.client.login(username="learner", password="pass12345")
        self.level = Level.objects.create(
            title="Test level",
            description="Move right twice.",
            difficulty=1,
            grid_json={"width": 3, "height": 1, "robot": [0, 0], "walls": [], "key": None, "door": None, "exit": [2, 0], "ideal_commands": 2},
            objective="Reach the exit.",
            expected_concepts="movement",
        )

    def test_run_code_success_records_attempt_and_xp(self):
        response = self.client.post(reverse("run_code_api", args=[self.level.id]), {"code": "move_right()\nmove_right()"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])
        self.assertEqual(Attempt.objects.count(), 1)
        self.user.profile.refresh_from_db()
        self.assertEqual(self.user.profile.total_xp, 70)

    def test_run_code_rejects_unsafe_code(self):
        response = self.client.post(reverse("run_code_api", args=[self.level.id]), {"code": "eval('1+1')"}, content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["success"])
        self.assertEqual(Attempt.objects.count(), 1)
