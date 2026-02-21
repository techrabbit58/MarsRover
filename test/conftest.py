import functools
from collections.abc import Callable

import pytest

from marsexploration import rover


@pytest.fixture
def rover_execute() -> Callable[[str, str], str]:
    return functools.partial(rover.execute, plateau_max="5 5")
