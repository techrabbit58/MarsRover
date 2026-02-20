import functools
from collections.abc import Callable

import pytest

from marsrover import navigation


@pytest.fixture
def rover_execute() -> Callable[[str, str], str]:
    return functools.partial(navigation.execute_rover, plateau_max="5 5")
