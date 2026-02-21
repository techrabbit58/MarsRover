COMPASS_POINTS = "NWSE"  # compass points in counterclockwise order

"""
Turn left means to take the next direction counterclockwise, wrapping around at the end of the list.
Turn right once is the same effect as turning left three times wrapping around at the end of the list.
"""
_turns = {
    "L": lambda heading: COMPASS_POINTS[(COMPASS_POINTS.index(heading) + 1) % 4],
    "R": lambda heading: COMPASS_POINTS[(COMPASS_POINTS.index(heading) + 3) % 4],
}

"""
The origin of the square grid is at x=0 and y=0.
Given the direction of a rover is N and it receives an M instruction, 
the rover shall try to do one step like y+1, 
but shall not change it's x coordinate.
One step to the North means going +1 along the y-axis and none along x.
One step to the South means going -1 along the y-axis and none along x.
One step to the East means going +1 along the x-axis and none along y.
One step to the West means going -1 along the x-axis and none along y.
"""
_moves = dict(zip(COMPASS_POINTS, (
    lambda x, y: (int(x), int(y) + 1),  # N
    lambda x, y: (int(x) - 1, int(y)),  # W
    lambda x, y: (int(x), int(y) - 1),  # S
    lambda x, y: (int(x) + 1, int(y)),  # E
)))


def execute(position: str, instructions: str, *, plateau_max: str) -> str:
    x, y, heading = position.split(" ")
    max_x, max_y = map(int, plateau_max.split())
    success = True
    for instruction in instructions:
        if instruction == "M":
            nx, ny = _moves[heading](x, y)
            if 0 <= nx <= max_x and 0 <= ny <= max_y:
                x, y = nx, ny
            else:
                success = False
                break
        else:
            heading = _turns[instruction](heading)
    return f"{x} {y} {heading}" if success else f"W {x} {y} {heading} EDGE"
