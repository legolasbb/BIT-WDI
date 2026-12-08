from pathlib import Path
from runpy import run_path

import pytest

uszkodzone_sudoku = run_path(str(Path(__file__).with_name("uszkodzone_sudoku.py")))[
    "uszkodzone_sudoku"
]


VALID_BOARD = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


@pytest.mark.parametrize(
    "expected",
    [
        pytest.param((0, 0, 0, 1), id="example-from-statement"),
        pytest.param((1, 3, 1, 8), id="same-row-different-blocks"),
        pytest.param((2, 0, 4, 0), id="same-column-different-blocks"),
        pytest.param((6, 5, 8, 5), id="same-column-and-block"),
        pytest.param((1, 1, 2, 2), id="same-block"),
        pytest.param((2, 2, 5, 7), id="different-rows-columns-and-blocks"),
        pytest.param((0, 0, 8, 8), id="opposite-corners"),
        pytest.param((0, 8, 8, 0), id="other-diagonal"),
        pytest.param((8, 7, 8, 8), id="end-of-last-row"),
    ],
)
def test_repair_sudoku(expected):
    r1, c1, r2, c2 = expected
    board = [row[:] for row in VALID_BOARD]
    board[r1][c1], board[r2][c2] = board[r2][c2], board[r1][c1]
    original = [row[:] for row in board]

    assert uszkodzone_sudoku(board) == expected
    assert board == original


def test_different_board():
    # Transpozycja i zmiana cyfr zachowują poprawność sudoku.
    board = [[10 - VALID_BOARD[c][r] for c in range(9)] for r in range(9)]
    board[1][7], board[5][1] = board[5][1], board[1][7]
    original = [row[:] for row in board]

    assert uszkodzone_sudoku(board) == (1, 7, 5, 1)
    assert board == original
