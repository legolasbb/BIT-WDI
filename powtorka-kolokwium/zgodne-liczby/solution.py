def prime_factors(number: int) -> set[int]:
    factors = set()
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            factors.add(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor += 1

    if number > 1:
        factors.add(number)
    return factors


def count_compatible(values: list[int]) -> int:
    factors_by_index = [prime_factors(number) for number in values]
    count = 0

    for index, factors in enumerate(factors_by_index):
        first = max(0, index - 2)
        stop = min(len(values), index + 3)
        for neighbor in range(first, stop):
            if neighbor != index and factors_by_index[neighbor] == factors:
                count += 1
                break

    return count
