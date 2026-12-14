from pathlib import Path
from runpy import run_path

import pytest

cycle = run_path(
    str(Path(__file__).with_name("najkrotszy_cykl.py"))
)["cycle"]


@pytest.mark.parametrize(
    ("values", "start", "expected_length"),
    [
        pytest.param([6, 2, 2, 9], 0, 2, id="example"),
        pytest.param([2, 2, 4, 2, 4, 9, 4, 2, 9], 5, 5, id="start-with-left-jump"),
        pytest.param([6, 2, 4, 9, 4, 2, 9], 0, 2, id="shorter-of-two-cycles"),
        pytest.param([6, 2, 2, 3], 3, 0, id="prime-has-no-allowed-factor"),
        pytest.param([8, 2, 2, 9, 4, 2, 9], 0, 0, id="prime-factors-only"),
        pytest.param([9, 6, 2, 2], 0, 0, id="no-negative-indices"),
        pytest.param([4, 2, 4, 2, 4, 9, 4, 2, 9], 0, 0, id="cycle-excludes-start"),
        pytest.param(
            [4, 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 121, 4, 2, 9],
            0,
            9,
            id="nine-jumps-allowed",
        ),
        pytest.param(
            [4, 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 169, 4, 2, 9],
            0,
            0,
            id="ten-jumps-exceeds-limit",
        ),
    ],
)
def test_cycle(values, start, expected_length):
    assert cycle(values, start) == expected_length
