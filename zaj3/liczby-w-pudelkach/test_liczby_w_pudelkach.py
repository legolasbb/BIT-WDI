from pathlib import Path
from runpy import run_path

import pytest

sum_boxes = run_path(str(Path(__file__).with_name("liczby_w_pudelkach.py")))["sum_boxes"]


@pytest.mark.parametrize(
    ("box", "expected_sum"),
    [
        ([], 0),
        ([0], 0),
        ([2, 3, 5], 10),
        ([2, [3, [4]], [], 1], 10),
        ([[[]], []], 0),
        ([[5, -8], 1], -2),
        ([[1, 2], [3, [4]], [[5]]], 15),
        ([[[[7]]]], 7),
    ],
)
def test_sum_boxes(box, expected_sum):
    assert sum_boxes(box) == expected_sum
