# Zgodne liczby — opracowanie

## Rozwiązanie proste

Przy porównywaniu każdej pary sąsiadów możemy obliczyć oba rozkłady od nowa. Poniżej sprawdzamy dzielniki od 2 w górę, aż rozłożymy całą liczbę.

```python
def prime_factors(number):
    factors = set()
    divisor = 2
    while number > 1:
        while number % divisor == 0:
            factors.add(divisor)
            number //= divisor
        divisor += 1
    return factors


def count_compatible(values):
    count = 0

    for index, number in enumerate(values):
        for offset in (-2, -1, 1, 2):
            neighbor = index + offset
            if 0 <= neighbor < len(values):
                if prime_factors(number) == prime_factors(values[neighbor]):
                    count += 1
                    break

    return count
```

Dla liczby pierwszej sprawdzamy dzielniki aż do samej liczby. Jeśli `M` jest największą wartością w tablicy, czas w najgorszym przypadku to `O(nM)`. Trzymamy tylko zbiory dla bieżącego porównania.

## Rozwiązanie szybsze

Najpierw dla każdej pozycji obliczamy zbiór dzielników pierwszych zapisanej na niej liczby. Potem dla każdej pozycji wystarczą porównania z maksymalnie czterema sąsiadami.

## Rozkład na czynniki pierwsze

Sprawdzamy dzielniki od 2 w górę. Gdy znajdziemy dzielnik, zapisujemy go w zbiorze i usuwamy z liczby wszystkie jego wystąpienia. Po wypróbowaniu mniejszych dzielników liczba pozostała po dzieleniu nie jest już przez nie podzielna. Dzięki temu każdy kolejny znaleziony dzielnik jest pierwszy.

Wystarczy sprawdzać dzielniki do pierwiastka z pozostałej liczby. Gdyby liczba złożona pozostała po pętli, jeden z jej czynników byłby co najwyżej równy jej pierwiastkowi i zostałby wcześniej znaleziony. Dlatego jeśli po pętli pozostała liczba większa od 1, dodajemy ją jako ostatni czynnik pierwszy.

## Przeglądanie sąsiadów

Dla indeksu `index` sprawdzamy zakres od `index - 2` do `index + 2` włącznie, przycięty do granic listy. Pomijamy sam indeks. Po znalezieniu zgodnego sąsiada zwiększamy wynik o 1 i kończymy sprawdzanie tej pozycji. Dzięki temu pozycja zostaje policzona raz, nawet jeśli pasuje do kilku sąsiadów.

Dla `[6, 5, 24, 8]` otrzymujemy zbiory `{2, 3}`, `{5}`, `{2, 3}` i `{2}`. Zbiory na pozycjach 0 i 2 są równe, a pozycje dzielą dwa kroki. Obie pozycje wchodzą do wyniku, więc zwracamy 2.

## Koszt

Wykonujemy `n` rozkładów z ograniczeniem do pierwiastka i maksymalnie `4n` porównań zbiorów. Czas wynosi `O(n√M)`, a przechowanie wszystkich zbiorów wymaga do `O(n log M)` pamięci. Przy ograniczeniu `M ≤ 999` oba warianty działają liniowo względem długości listy, ale wersja szybsza sprawdza mniej dzielników i nie powtarza rozkładów.

## Kod rozwiązania

```python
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
```

[Implementacja w Pythonie](solution.py)
