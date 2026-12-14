from pathlib import Path
from runpy import run_path

import pytest

bridge = run_path(
    str(Path(__file__).with_name("mosty_miedzy_wyspami.py"))
)["bridge"]


@pytest.mark.parametrize(
    ("board", "expected_pairs"),
    [
        pytest.param(
            [[1, -2, 2], [-8, -8, -1], [3, -5, 3]],
            {(2, 3)},
            id="vertical-bridge-wins",
        ),
        pytest.param(
            [[-4, -4, -4], [6, -2, 9], [-4, -4, -4]],
            {(6, 9)},
            id="horizontal-bridge-only",
        ),
        pytest.param(
            [
                [1, -4, -4, 2],
                [-3, -6, -6, -6],
                [-3, -6, -6, -6],
                [3, -6, -6, 4],
            ],
            {(1, 3)},
            id="sum-depths-along-the-bridge",
        ),
        pytest.param(
            [[1, -1, 1], [-3, -8, -3], [2, -2, 3]],
            {(2, 3)},
            id="distinct-islands",
        ),
        pytest.param(
            [[1, -1, 2], [-4, -4, -4], [3, -1, 4]],
            {(1, 2), (3, 4)},
            id="tie-between-pairs",
        ),
        pytest.param(
            [[1, 2, -5], [-2, -8, -5], [3, -5, -5]],
            {(1, 3)},
            id="bridge-must-cross-water",
        ),
    ],
)
def test_bridge(board, expected_pairs):
    result = bridge(board)

    assert isinstance(result, tuple)
    assert tuple(sorted(result)) in expected_pairs
