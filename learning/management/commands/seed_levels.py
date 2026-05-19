from django.core.management.base import BaseCommand

from learning.models import Badge, Level


LEVELS = [
    {
        "title": "Level 1: Basic movement",
        "description": "Move the robot across a clear path to reach the exit.",
        "difficulty": 1,
        "objective": "Reach the exit using movement commands.",
        "expected_concepts": "sequence, movement",
        "grid_json": {"width": 6, "height": 5, "robot": [0, 2], "walls": [], "key": None, "door": None, "exit": [5, 2], "ideal_commands": 5},
    },
    {
        "title": "Level 2: Collect a key",
        "description": "Navigate to the key, collect it, then reach the exit.",
        "difficulty": 2,
        "objective": "Use collect_key() after moving onto the key tile.",
        "expected_concepts": "sequence, item collection",
        "grid_json": {"width": 6, "height": 5, "robot": [0, 1], "walls": [[2, 0], [2, 1], [2, 2]], "key": [1, 3], "door": None, "exit": [5, 3], "ideal_commands": 8},
    },
    {
        "title": "Level 3: Open a door",
        "description": "Collect the key and open the door blocking the exit path.",
        "difficulty": 3,
        "objective": "Collect the key, stand next to the door, call open_door(), and reach the exit.",
        "expected_concepts": "state, ordering",
        "grid_json": {"width": 7, "height": 5, "robot": [0, 2], "walls": [[3, 0], [3, 1], [3, 3], [3, 4]], "key": [1, 1], "door": [3, 2], "exit": [6, 2], "ideal_commands": 10},
    },
    {
        "title": "Level 4: Repeated movement",
        "description": "Practise repeated movement commands around walls.",
        "difficulty": 4,
        "objective": "Use repeated movement commands to route around the maze.",
        "expected_concepts": "repetition by sequencing, planning",
        "grid_json": {"width": 7, "height": 6, "robot": [0, 5], "walls": [[1, 4], [2, 4], [3, 4], [3, 3], [3, 2], [5, 1], [5, 2], [5, 3]], "key": None, "door": None, "exit": [6, 0], "ideal_commands": 11},
    },
    {
        "title": "Level 5: Key, door, and exit",
        "description": "Combine movement, key collection, door opening, and exit navigation.",
        "difficulty": 5,
        "objective": "Collect the key, open the door, avoid walls, and reach the exit.",
        "expected_concepts": "decomposition, state, sequencing",
        "grid_json": {"width": 8, "height": 6, "robot": [0, 0], "walls": [[2, 0], [2, 1], [2, 2], [4, 3], [5, 3], [6, 3]], "key": [1, 4], "door": [3, 2], "exit": [7, 5], "ideal_commands": 18},
    },
]


class Command(BaseCommand):
    help = "Seed CodeQuest AI starter levels and badges."

    def handle(self, *args, **options):
        for data in LEVELS:
            Level.objects.update_or_create(title=data["title"], defaults=data)
        Badge.objects.get_or_create(name="First Quest", defaults={"description": "Completed your first CodeQuest level.", "icon": "sparkles"})
        Badge.objects.get_or_create(name="Efficient Coder", defaults={"description": "Solved a level using a compact command sequence.", "icon": "zap"})
        self.stdout.write(self.style.SUCCESS("Seeded CodeQuest AI levels."))
