COMPASS_POINTS = "NWSE"


def _rotate_left(compass_points: str) -> str:
    return compass_points[1:] + compass_points[0]


def _rotate_right(compass_points: str) -> str:
    return compass_points[-1] + compass_points[:-1]


_turns = {
    "L": lambda heading: _rotate_left(COMPASS_POINTS)[COMPASS_POINTS.index(heading)],
    "R": lambda heading: _rotate_right(COMPASS_POINTS)[COMPASS_POINTS.index(heading)],
}

_moves = dict(zip(COMPASS_POINTS, (
    lambda x, y: (int(x), int(y) + 1),  # N
    lambda x, y: (int(x) - 1, int(y)),  # W
    lambda x, y: (int(x), int(y) - 1),  # S
    lambda x, y: (int(x) + 1, int(y)),  # E
)))


def execute_rover(position: str, instructions: str, *, plateau_max: str) -> str:
    x, y, heading = position.split(" ")
    max_x, max_y = map(int, plateau_max.split())
    for instruction in instructions:
        if instruction == "M":
            nx, ny = _moves[heading](x, y)
            if 0 <= nx <= max_x and 0 <= ny <= max_y:
                x, y = nx, ny
            else:
                return f"W {x} {y} {heading} EDGE"
        else:
            heading = _turns[instruction](heading)
    return f"{x} {y} {heading}"
