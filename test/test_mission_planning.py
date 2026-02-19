import pytest

from marsrover.deployment import Mission


@pytest.fixture(scope="module")
def agenda() -> str:
    return """
    5 5
    1 2 N
    LMLMLMLMM
    3 3 E
    MMRMMRMRRM
    """


def test_mission_can_be_created_with_tokenized_agenda(agenda):
    mission = Mission(agenda=agenda)
    assert mission.agenda == ["5 5", "1 2 N", "LMLMLMLMM", "3 3 E", "MMRMMRMRRM"]
