import re

from . import navigation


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
        if not re.match(r"^\d+\s\d+\s[NESW]$", start):
            return f"F {start} BAD ROVER START"
        feedbacks.append(navigation.execute_rover(start, instructions, plateau_max=plateau_max))

    return "\n".join(feedbacks)
