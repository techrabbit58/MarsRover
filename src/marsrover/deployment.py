import re


class Mission:
    def __init__(self, *, agenda: str) -> None:
        self.agenda = [line for line in map(str.strip, agenda.split('\n')) if line]
