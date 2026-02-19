import pytest

from marsrover import navigation


@pytest.mark.parametrize("plateau_max", ["5 5"])
@pytest.mark.parametrize("rover_start, instructions, expected_stop", [
    ("1 2 N", "LMLMLMLMM", "1 3 N"),
    ("3 3 E", "MMRMMRMRRM", "5 1 E"),
])
def test_logic_acceptable_for_single_rover(plateau_max, rover_start, instructions, expected_stop, rover_execute):
    rover_stop = navigation.rover_execute(rover_start, instructions, plateau_max=plateau_max)
    assert rover_stop == expected_stop
