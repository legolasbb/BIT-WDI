from pathlib import Path
from runpy import run_path

import pytest

pattern_digit = run_path(
    str(Path(__file__).with_name("cyfra_we_wzorze.py"))
)["pattern_digit"]


@pytest.mark.parametrize(
    ("level", "index", "expected_digit"),
    [
        (1, 0, "1"),
        (3, 0, "1"),
        (3, 3, "3"),
        (3, 5, "2"),
        (3, 6, "1"),
        (9, 127, "8"),
        (9, 254, "1"),
        (9, 255, "9"),
        (9, 256, "1"),
        (9, 383, "8"),
        (9, 510, "1"),
    ],
)
def test_pattern_digit(level, index, expected_digit):
    assert pattern_digit(level, index) == expected_digit
