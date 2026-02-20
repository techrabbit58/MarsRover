import pytest

from marsrover import mission

"""
    H A P P Y   P A T H
"""

@pytest.fixture(scope="module")
def agenda() -> str:
    return """
    5 5
    1 2 N
    LMLMLMLMM
    3 3 E
    MMRMMRMRRM
    """


@pytest.fixture(scope="module")
def expected_feedback() -> str:
    return "\n".join(("1 3 N", "5 1 E"))


def test_mission_can_be_controlled_by_an_agenda(agenda, expected_feedback):
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == expected_feedback


"""
    H A N D L E   E R R O R S
"""

def test_mission_rejected_due_to_incomplete_agenda():
    agenda = """
    5 5
    1 1 N
    """  # agenda has even lines count, must be incomplete
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == "F INCOMPLETE"


def test_mission_rejected_due_to_bad_plateau_max():
    agenda = """
    1 1 N
    RRRR
    2 2 E
    """  # odd number of lines, but first line is not a plateau_max value
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == "F 1 1 N BAD PLATEAU MAX"


def test_mission_rejected_due_to_bad_rover_start_location_1():
    agenda = """
    5 5
    1 1
    LRLRLR
    """  # agenda rejected because of a bad rover specification
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == "F 1 1 BAD ROVER START"


def test_mission_rejected_due_to_bad_rover_start_location_2():
    agenda = """
    5 5
    1 1 X
    LRLRLR
    """  # agenda rejected because of a bad rover specification
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == "F 1 1 X BAD ROVER START"


def test_mission_accomplished_with_warnings():
    agenda = """
    1 1
    0 0 N
    MMM
    """  # rover stops at plateau's edge
    feedback = mission.execute_squad(agenda=agenda)
    assert feedback == "W 0 1 N EDGE"


# TODO: Let the mission control know about errors during the execution.
# Rovers cannot throw exceptions and may not change to undefined behaviour in case of an error.
# TODO: Ensure that rovers show predictable behaviour.
