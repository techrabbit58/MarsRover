import pytest

from marsrover.navigation import rover_execute, set_plateau


@pytest.mark.parametrize("actual_position", ["0 0 N", "0 0 E", "0 0 S", "0 0 W"])
def test_rover_stays_unchanged_if_no_instructions(actual_position):
    new_position = rover_execute(actual_position, "")
    assert new_position == actual_position


@pytest.mark.parametrize("actual_position, instructions, expected_position", [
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
def test_rover_turns_left_or_right_but_stays_in_place(actual_position, instructions, expected_position):
    new_position = rover_execute(actual_position, instructions)
    assert new_position == expected_position


@pytest.mark.parametrize("actual_position, instructions, expected_position", [
    ("0 0 N", "M", "0 1 N"),
    ("0 0 N", "MM", "0 2 N"),
    ("0 0 E", "MMM", "3 0 E"),
    ("3 3 S", "MMM", "3 0 S"),
    ("3 3 W", "MMM", "0 3 W"),
])
def test_rover_moves_forward__but_keeps_heading(actual_position, instructions, expected_position):
    new_position = rover_execute(actual_position, instructions)
    assert new_position == expected_position


@pytest.mark.parametrize("actual_position, instructions, expected_position, plateau_max", [
    ("0 0 S", "M", "0 0 S", "5 5"),
    ("0 0 W", "M", "0 0 W", "5 5"),
    ("5 5 N", "M", "5 5 N", "5 5"),
    ("5 5 E", "M", "5 5 N", "5 5"),
])
def test_rover_stops_at_plateu_edges(actual_position, instructions, expected_position, plateau_max):
    set_plateau(plateau_max)
    new_position = rover_execute(actual_position, instructions)
    assert new_position == actual_position
