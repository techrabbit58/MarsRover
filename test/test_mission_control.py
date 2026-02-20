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

# TODO: What happens if the agenda is incomplete?
# TODO: What happens if a rover reaches the edge of the plateau during it's mission?
# TODO: Let the mission control know about errors during the execution.
# Rovers cannot throw exceptions and may not change to undefined behaviour in case of an error.
# TODO: Ensure that rovers show predictable behaviour.
