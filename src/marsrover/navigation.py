COMPASS_POINTS = "NWSE"


def _rol(compass_points: str) -> str:
    return compass_points[1:] + compass_points[0]


def _ror(compass_points: str) -> str:
    return compass_points[-1] + compass_points[:-1]


_turns = {
    "L": lambda heading: _rol(COMPASS_POINTS)[COMPASS_POINTS.index(heading)],
    "R": lambda heading: _ror(COMPASS_POINTS)[COMPASS_POINTS.index(heading)],
}

_moves = dict(zip(COMPASS_POINTS, (
    lambda x, y: (x, int(y) + 1),  # N
    lambda x, y: (int(x) - 1, y),  # W
    lambda x, y: (x, int(y) - 1),  # S
    lambda x, y: (int(x) + 1, y),  # E
)))


def rover_execute(position: str, instructions: str) -> str:
    x, y, heading = position.split(" ")
    for instruction in instructions:
        if instruction == "M":
            x, y = _moves[heading](x, y)
        else:
            heading = _turns[instruction](heading)
    return f"{x} {y} {heading}"
