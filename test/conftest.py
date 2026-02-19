import functools
from collections.abc import Callable

import pytest

from marsrover import navigation


@pytest.fixture(autouse=True, scope='package')
def rover_execute() -> Callable[[str, str], str]:
    return functools.partial(navigation.rover_execute, plateau_max="5 5")
