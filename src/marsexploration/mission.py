import re

from . import rover

is_start_location = re.compile(r"^\d+\s\d+\s[NESW]$")
are_instructions_valid = re.compile(r"^[LRM]+$")


def execute_squad(*, agenda: str) -> str:
    lines = [line for line in map(str.strip, agenda.split('\n')) if line]

    if len(lines) % 2 != 1:
        return "F INCOMPLETE"

    plateau_max = lines[0]
    if not re.match(r"^\d+\s\d+$", plateau_max):
        return f"F {plateau_max} BAD PLATEAU MAX"

    feedbacks = []
    for i in range(1, len(lines), 2):
        start, instructions = lines[i:i + 2]
        if is_start_location.match(start) and are_instructions_valid.match(instructions):
            feedbacks.append(rover.execute(start, instructions, plateau_max=plateau_max))
        else:
            feedbacks.append(f"W {start} SKIP BAD ROVER")

    return "\n".join(feedbacks)
