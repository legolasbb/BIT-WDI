from pathlib import Path
from runpy import run_path

import pytest

dwie_wieze = run_path(str(Path(__file__).with_name("dwie_wieze.py")))["dwie_wieze"]


@pytest.mark.parametrize(
    ("board", "expected"),
    [
        pytest.param(
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            (0, 0, 1, 1),
            id="positive-example",
        ),
        pytest.param(
            [[-1, -2], [-3, -4]],
            (1, 0, 1, 1),
            id="negative-example",
        ),
        pytest.param([[0, 0], [0, 0]], (0, 0, 0, 1), id="tie"),
        pytest.param(
            [[0, 8, 0], [8, -5, 8], [0, 8, 0]],
            (0, 0, 1, 1),
            id="shared-cells-counted-once",
        ),
        pytest.param(
            [[-3, 8, -8, 4], [-7, -1, -4, -7], [-8, 3, -5, 1], [2, 7, -8, 1]],
            (1, 1, 1, 3),
            id="rooks-in-same-row",
        ),
        pytest.param(
            [[-3, -7, -8, 2], [8, -1, 3, 7], [-8, -4, -5, -8], [4, -7, 1, 1]],
            (1, 1, 3, 1),
            id="rooks-in-same-column",
        ),
        pytest.param(
            [[1, 1, 2, 3], [-1, 3, -1, 4], [4, 1, 5, 4], [5, 0, 3, 6]],
            (2, 3, 3, 1),
            id="rooks-in-different-rows-and-columns",
        ),
        pytest.param(
            [[1] * 5 for _ in range(5)],
            (0, 0, 1, 1),
            id="larger-uniform-board",
        ),
    ],
)
def test_rook_placement(board, expected):
    original = [row[:] for row in board]
    assert dwie_wieze(board) == expected
    assert board == original
