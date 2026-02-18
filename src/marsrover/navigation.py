import sys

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
    lambda x, y: (int(x), int(y) + 1),  # N
    lambda x, y: (int(x) - 1, int(y)),  # W
    lambda x, y: (int(x), int(y) - 1),  # S
    lambda x, y: (int(x) + 1, int(y)),  # E
)))

"""
Rovers shall not be allowed to move to another position if they do not know the
eastern and northern bboundaries of the plateau they are traveling across.
With the current default, rovers may crash when accidentally going over board.
"""
_plateau_max: tuple[int, int] = sys.maxsize, sys.maxsize  # TODO: This is dangerous! Fix it.


def set_plateau(max_position: str):
    global _plateau_max
    max_x, max_y = max_position.split()
    _plateau_max = int(max_x), int(max_y)


def rover_execute(position: str, instructions: str) -> str:
    x, y, heading = position.split(" ")
    max_x, max_y = _plateau_max
    for instruction in instructions:
        if instruction == "M":
            nx, ny = _moves[heading](x, y)
            if 0 <= nx <= max_x and 0 <= ny <= max_y:
                x, y = nx, ny
        else:
            heading = _turns[instruction](heading)
    return f"{x} {y} {heading}"
