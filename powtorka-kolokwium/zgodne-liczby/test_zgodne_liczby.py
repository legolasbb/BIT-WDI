from pathlib import Path
from runpy import run_path

import pytest

count_compatible = run_path(
    str(Path(__file__).with_name("zgodne_liczby.py"))
)["count_compatible"]


@pytest.mark.parametrize(
    ("values", "expected_count"),
    [
        pytest.param([], 0, id="empty"),
        pytest.param([6], 0, id="single-element"),
        pytest.param([6, 8, 24], 2, id="distance-two"),
        pytest.param([6, 5, 7, 24], 0, id="distance-three"),
        pytest.param([6, 12, 24, 8], 3, id="count-each-position-once"),
        pytest.param([13, 36, 169], 2, id="prime-and-its-square"),
        pytest.param([40, 60], 0, id="one-extra-prime-factor"),
        pytest.param([999, 111], 2, id="upper-bound"),
        pytest.param(
            [2, 3, 4, 5, 7, 6, 23, 24, 12, 13, 14, 15, 16, 45],
            7,
            id="exam-example",
        ),
    ],
)
def test_count_compatible(values, expected_count):
    assert count_compatible(values) == expected_count
