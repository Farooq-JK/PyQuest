from django.test import SimpleTestCase

from games.engine import simulate_level


class GameEngineTests(SimpleTestCase):
    def test_success_when_robot_reaches_exit(self):
        grid = {"width": 3, "height": 1, "robot": [0, 0], "walls": [], "key": None, "door": None, "exit": [2, 0]}
        success, message, actions = simulate_level(grid, ["move_right", "move_right"])
        self.assertTrue(success)
        self.assertEqual(len(actions), 2)
        self.assertEqual(message, "Level complete.")

    def test_wall_collision_fails(self):
        grid = {"width": 3, "height": 1, "robot": [0, 0], "walls": [[1, 0]], "key": None, "door": None, "exit": [2, 0]}
        success, message, _ = simulate_level(grid, ["move_right"])
        self.assertFalse(success)
        self.assertIn("wall", message)

    def test_door_requires_key(self):
        grid = {"width": 4, "height": 1, "robot": [0, 0], "walls": [], "key": [0, 0], "door": [2, 0], "exit": [3, 0]}
        success, message, _ = simulate_level(grid, ["move_right", "open_door"])
        self.assertFalse(success)
        self.assertIn("key", message.lower())
