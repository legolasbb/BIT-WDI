from pathlib import Path
from runpy import run_path

import pytest

najlepsza_lokalizacja = run_path(str(Path(__file__).with_name("najlepsza_lokalizacja.py")))[
    "najlepsza_lokalizacja"
]


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        pytest.param([[1, 2, 3], [4, 1, 5], [6, 7, 8]], (1, 1), id="example"),
        pytest.param([[2, -1, 3, 4]], (0, 1), id="single-row"),
        pytest.param([[2], [-1], [3], [4]], (1, 0), id="single-column"),
        pytest.param([[-5]], (0, 0), id="single-cell"),
        pytest.param([[0, 0, 0], [0, 0, 0]], (0, 0), id="all-cells-tied"),
        pytest.param([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]], (0, 0), id="negative-sums"),
        pytest.param([[99, 1], [1, 1]], (0, 1), id="exclude-center-value"),
        pytest.param([[0, 1], [1, 0]], (0, 0), id="tie-across-rows"),
        pytest.param([[0, 0, 0], [0, 0, 9]], (0, 1), id="diagonal-neighbors"),
        pytest.param([[1, 2, 3, 4], [1, 2, 3, 4]], (0, 2), id="rectangular-grid"),
        pytest.param([[0, -10], [0, 10]], (0, 1), id="best-corner"),
    ],
)
def test_best_location(grid, expected):
    original = [row[:] for row in grid]

    assert najlepsza_lokalizacja(grid) == expected
    assert grid == original
