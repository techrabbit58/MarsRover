from . import navigation


def execute_squad(*, agenda: str) -> str:
    lines = [line for line in map(str.strip, agenda.split('\n')) if line]
    plateau_max = lines[0]
    feedbacks = []
    for i in range(1, len(lines), 2):
        start, instructions = lines[i:i + 2]
        feedbacks.append(navigation.execute_rover(start, instructions, plateau_max=plateau_max))
    return "\n".join(feedbacks)
