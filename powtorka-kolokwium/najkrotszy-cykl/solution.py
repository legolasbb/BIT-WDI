from collections import deque
from collections.abc import Iterator


def prime_steps(number: int, max_step: int) -> Iterator[int]:
    remaining = number
    divisor = 2
    while divisor <= max_step and divisor * divisor <= remaining:
        if remaining % divisor == 0:
            yield divisor
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1

    if 1 < remaining < number and remaining <= max_step:
        yield remaining


def cycle(values: list[int], start: int) -> int:
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        index, distance = queue.popleft()
        if distance == 9:
            continue

        number = values[index]
        if number % 2 == 0:
            direction = 1
            max_step = len(values) - 1 - index
        else:
            direction = -1
            max_step = index

        for step in prime_steps(number, max_step):
            target = index + direction * step
            if target == start:
                return distance + 1
            if target not in visited:
                visited.add(target)
                queue.append((target, distance + 1))

    return 0
