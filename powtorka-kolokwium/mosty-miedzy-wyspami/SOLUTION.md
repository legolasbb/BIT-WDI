# Mosty między wyspami — opracowanie

Most mieści się w jednym wierszu lub jednej kolumnie. Patrząc na pojedynczą linię, szukamy więc odcinków oceanu, które z obu stron mają pole lądu.

## Rozwiązanie proste

W każdej linii sprawdzamy każdą parę zakończeń. Po sprawdzeniu numerów wysp odczytujemy wszystkie pola pomiędzy nimi, żeby zweryfikować odcinek i zsumować głębokości.

```python
from itertools import chain


def bridge(board):
    best_cost = float("inf")
    best_pair = None

    for line in chain(board, zip(*board)):
        for left in range(len(line)):
            first_island = line[left]
            if first_island < 0:
                continue

            for right in range(left + 2, len(line)):
                second_island = line[right]
                if second_island < 0 or first_island == second_island:
                    continue

                water = line[left + 1:right]
                if all(field < 0 for field in water):
                    cost = -sum(water)
                    if cost < best_cost:
                        best_cost = cost
                        best_pair = (first_island, second_island)

    return best_pair
```

Na planszy o boku `n` jest `2n` linii, w każdej do `O(n²)` par pól, a sprawdzenie pary zajmuje do `O(n)` czasu. Całość zajmuje `O(n⁴)` czasu i `O(n)` pamięci dodatkowej.

## Rozwiązanie szybsze — skanowanie linii

Zapamiętujemy numer ostatniej napotkanej wyspy i sumę głębokości od tamtego pola. Każde pole oceanu zwiększa tę sumę o swoją głębokość. Gdy trafiamy na ląd, mamy kandydata na most, jeżeli wcześniej napotkaliśmy już ląd, drugi koniec należy do innej wyspy i po drodze było przynajmniej jedno pole oceanu.

Po każdym polu lądu zapamiętujemy jego numer i zerujemy koszt. To ważne również wtedy, gdy trafimy ponownie na tę samą wyspę. Most zaczynający się dalej wstecz przechodziłby przez to pole lądu. Zewnętrzne odcinki oceanu, które mają ląd tylko z jednej strony, nie tworzą kandydatów.

## Wybór wyniku

Każdy poprawny most to cały odcinek oceanu między dwoma kolejnymi polami lądu w danej linii. Powyższy skan przegląda wszystkie takie odcinki. Stosujemy ten sam skan do wierszy i do kolumn, które `zip(*board)` podaje kolejno jako krotki.

Każdego kandydata zapisujemy jako krotkę z kosztem na początku, a dalej z numerami wysp. `min` porównuje najpierw koszty, więc wybiera jednego z najtańszych kandydatów. Zwracamy tylko numery wysp.

W przykładzie z treści kolumna `[2, -1, 3]` daje połączenie wysp 2 i 3 o koszcie 1. Jest ono tańsze od mostu w pierwszym wierszu `[1, -2, 2]`, który kosztuje 2.

## Koszt

Na planszy `n × n` każde pole czytamy raz podczas skanowania wierszy i raz podczas skanowania kolumn. Czas wynosi `O(n²)`. Kolumny tworzymy po jednej, a kandydatów rozpatrujemy w miarę ich znajdowania, więc pamięć dodatkowa wynosi `O(n)`.

## Kod rozwiązania

```python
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
```

[Implementacja w Pythonie](solution.py)
