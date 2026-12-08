from pathlib import Path
from runpy import run_path

import pytest

najcenniejsza_trasa = run_path(str(Path(__file__).with_name("najcenniejsza_trasa.py")))[
    "najcenniejsza_trasa"
]


@pytest.mark.parametrize(
    ("board", "expected"),
    [
        pytest.param(
            [[2, 3, 1, 8], [1, 9, 2, 1], [3, 6, 5, 2], [4, 1, 7, 3]],
            35,
            id="example-from-statement",
        ),
        pytest.param([[-1, -2], [-5, -3]], -6, id="all-negative"),
        pytest.param([[7]], 7, id="single-cell"),
        pytest.param([[-7]], -7, id="single-negative-cell"),
        pytest.param([[5, -8, 2, 3]], 2, id="single-row"),
        pytest.param([[5], [-8], [2], [3]], 2, id="single-column"),
        pytest.param([[0, 9, -50], [1, -50, -50], [100, 100, 1]], 202, id="greedy-trap"),
        pytest.param([[1, 2, 3], [4, 5, 6]], 16, id="wider-than-tall"),
        pytest.param([[1, 4], [2, 5], [3, 6]], 16, id="taller-than-wide"),
        pytest.param([[1, 1], [1, 1]], 3, id="multiple-optimal-paths"),
        pytest.param([[0, 0, 0], [0, 0, 0]], 0, id="all-zero"),
        pytest.param([[1] * 9 for _ in range(8)], 16, id="larger-board"),
        pytest.param([[1, -100], [-100, 1]], -98, id="diagonal-moves-forbidden"),
    ],
)
def test_most_valuable_path(board, expected):
    original = [row[:] for row in board]

    assert najcenniejsza_trasa(board) == expected
    assert board == original, "Nie wolno modyfikować planszy."
