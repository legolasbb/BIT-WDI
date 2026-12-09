from pathlib import Path
from runpy import run_path

import pytest

build_pattern = run_path(str(Path(__file__).with_name("zbuduj_wzor.py")))["build_pattern"]


@pytest.mark.parametrize(
    ("level", "expected_pattern"),
    [
        (0, ""),
        (1, "1"),
        (2, "121"),
        (3, "1213121"),
        (4, "121312141213121"),
    ],
)
def test_build_pattern(level, expected_pattern):
    assert build_pattern(level) == expected_pattern


@pytest.mark.parametrize("level", [5, 6, 7, 8, 9])
def test_pattern_wraps_previous_level(level):
    previous_pattern = build_pattern(level - 1)
    assert build_pattern(level) == previous_pattern + str(level) + previous_pattern
