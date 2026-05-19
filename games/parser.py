import ast


ALLOWED_COMMANDS = {
    "move_up",
    "move_down",
    "move_left",
    "move_right",
    "collect_key",
    "open_door",
}

SUSPICIOUS_NAMES = {"import", "open", "eval", "exec", "__import__", "compile", "input", "globals", "locals", "os", "sys"}


class CommandParseError(ValueError):
    pass


def parse_commands(source):
    if not source.strip():
        raise CommandParseError("Write at least one command before running the level.")

    try:
        tree = ast.parse(source, mode="exec")
    except SyntaxError as exc:
        raise CommandParseError(f"Syntax error near line {exc.lineno}. Use one command per line, such as move_right().") from exc

    commands = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.For, ast.While, ast.If, ast.With, ast.Try, ast.FunctionDef, ast.ClassDef)):
            raise CommandParseError("Only the approved game commands are allowed. Loops, imports, and Python blocks are disabled in this version.")
        if not isinstance(node, ast.Expr) or not isinstance(node.value, ast.Call):
            raise CommandParseError("Each line must be one approved command call, for example move_up().")
        call = node.value
        if not isinstance(call.func, ast.Name):
            raise CommandParseError("Method calls, attributes, and object access are not allowed.")
        command = call.func.id
        if command in SUSPICIOUS_NAMES or command not in ALLOWED_COMMANDS:
            raise CommandParseError(f"'{command}()' is not an approved command.")
        if call.args or call.keywords:
            raise CommandParseError("Commands do not accept arguments in this version.")
        commands.append(command)

    return commands
