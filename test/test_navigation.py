from hmac import new

import pytest

from marsrover.navigation import rover_execute


@pytest.mark.parametrize("actual_position", ["0 0 N", "0 0 E", "0 0 S", "0 0 W"])
def test_rover_stays_unchanged_if_no_instructions(actual_position):
    new_position = rover_execute(actual_position, "")
    assert new_position == actual_position


@pytest.mark.parametrize("actual_position, commands, expected_position", [
    ("0 0 N", "L", "0 0 W"),
    ("0 0 N", "LL", "0 0 S"),
    ("0 0 N", "LLL", "0 0 E"),
    ("0 0 N", "LLLL", "0 0 N"),
    ("0 0 N", "R", "0 0 E"),
    ("0 0 N", "RR", "0 0 S"),
    ("0 0 N", "RRR", "0 0 W"),
    ("0 0 N", "RRRR", "0 0 N"),
    ("0 0 S", "RLR", "0 0 W"),
])
def test_rover_turns_left_or_right_but_stays_in_place(actual_position, commands, expected_position):
    new_position = rover_execute(actual_position, commands)
    assert new_position == expected_position
