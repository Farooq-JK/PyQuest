from django.test import SimpleTestCase

from games.parser import CommandParseError, parse_commands


class SafeCommandParserTests(SimpleTestCase):
    def test_accepts_only_allowed_command_calls(self):
        commands = parse_commands("move_right()\nmove_down()\ncollect_key()")
        self.assertEqual(commands, ["move_right", "move_down", "collect_key"])

    def test_rejects_imports(self):
        with self.assertRaises(CommandParseError):
            parse_commands("import os\nmove_right()")

    def test_rejects_unknown_functions(self):
        with self.assertRaises(CommandParseError):
            parse_commands("teleport()")

    def test_rejects_arguments(self):
        with self.assertRaises(CommandParseError):
            parse_commands("move_right(3)")

    def test_rejects_loops_for_first_version(self):
        with self.assertRaises(CommandParseError):
            parse_commands("for i in range(3):\n    move_right()")
