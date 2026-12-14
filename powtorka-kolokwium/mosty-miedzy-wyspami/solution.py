from collections.abc import Iterable, Iterator
from itertools import chain


def bridge_candidates(line: Iterable[int]) -> Iterator[tuple[int, int, int]]:
    previous_island = None
    cost = 0

    for field in line:
        if field < 0:
            cost -= field
            continue

        if previous_island is not None and field != previous_island and cost > 0:
            yield cost, previous_island, field

        previous_island = field
        cost = 0


def bridge(board: list[list[int]]) -> tuple[int, int]:
    _, first_island, second_island = min(
        candidate
        for line in chain(board, zip(*board))
        for candidate in bridge_candidates(line)
    )
    return first_island, second_island
