MOVES = {
    "move_up": (0, -1),
    "move_down": (0, 1),
    "move_left": (-1, 0),
    "move_right": (1, 0),
}


def simulate_level(grid, commands):
    width = grid["width"]
    height = grid["height"]
    walls = {tuple(item) for item in grid.get("walls", [])}
    robot = tuple(grid["robot"])
    key = tuple(grid["key"]) if grid.get("key") else None
    door = tuple(grid["door"]) if grid.get("door") else None
    exit_tile = tuple(grid["exit"])
    has_key = False
    door_open = door is None
    actions = []

    for command in commands:
        if command in MOVES:
            dx, dy = MOVES[command]
            target = (robot[0] + dx, robot[1] + dy)
            if target[0] < 0 or target[1] < 0 or target[0] >= width or target[1] >= height:
                return False, f"{command} hits the edge of the map.", actions
            if target in walls:
                return False, f"{command} hits a wall.", actions
            if door and target == door and not door_open:
                return False, "The door is closed. Collect the key and call open_door() first.", actions
            robot = target
            actions.append({"type": command, "position": list(robot)})
        elif command == "collect_key":
            if key and robot == key:
                has_key = True
                actions.append({"type": "collect_key"})
            else:
                return False, "The robot must stand on the key before collect_key().", actions
        elif command == "open_door":
            if not door:
                return False, "This level has no door to open.", actions
            adjacent = abs(robot[0] - door[0]) + abs(robot[1] - door[1]) == 1
            if has_key and adjacent:
                door_open = True
                actions.append({"type": "open_door"})
            else:
                return False, "Stand next to the door with the key before open_door().", actions

    if robot == exit_tile:
        return True, "Level complete.", actions
    return False, "The commands ran, but the robot did not reach the exit.", actions
