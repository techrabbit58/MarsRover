_turns = {
    "L": "WSEN",
    "R": "ENWS",
}


def rover_execute(position: str, instructions: str) -> str:
    x, y, heading = position.split(" ")
    for instruction in instructions:
        heading = _turns[instruction]["NWSE".index(heading)]
    return f"{x} {y} {heading}"