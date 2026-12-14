# Najkrótszy cykl skoków — opracowanie

Każdy indeks jest pozycją, z której możemy wykonać kilka różnych skoków. Każdy skok kosztuje jeden krok. Aby znaleźć najkrótszy powrót, sprawdzamy najpierw pozycje dostępne po jednym skoku, potem po dwóch i tak dalej. To przeszukiwanie wszerz (BFS).

## Skoki z jednej pozycji

Parzystość liczby określa kierunek. Odległość do końca listy w tym kierunku wyznacza największy dopuszczalny skok. Szukamy dzielników pierwszych tylko do tej granicy, usuwając wszystkie wystąpienia znalezionego dzielnika. Pozostały po dzieleniu czynnik uwzględniamy, gdy jest większy od 1, mniejszy od początkowej liczby i mieści się w granicy. Jeśli mieści się w granicy, pętla skończyła się po przekroczeniu jego pierwiastka, więc pozostały czynnik jest pierwszy.

## Rozwiązanie z kolejką — przeszukiwanie wszerz

W kolejce trzymamy pary `(index, distance)`, gdzie `distance` oznacza liczbę dotychczasowych skoków. Zaczynamy od `(start, 0)`. Zdejmujemy pozycję z początku kolejki i rozpatrujemy skoki z tej pozycji. Odkryte pozycje dodajemy na koniec kolejki z odległością powiększoną o 1.

Pierwszy raz docieramy do nowej pozycji po najmniejszej możliwej liczbie skoków. Następne skoki z tej pozycji zależą tylko od jej indeksu, więc ponowne dotarcie tam dłuższą drogą nie daje krótszego powrotu do startu. Dlatego zwykłe pozycje dodajemy do kolejki tylko raz.

Powrót do `start` sprawdzamy **przed** sprawdzeniem, czy pozycja już była odwiedzona. Start jest w zbiorze od samego początku, ale skok na niego kończy poszukiwanie. Kolejka podaje pozycje w kolejności rosnącej odległości, więc pierwszy znaleziony powrót jest najkrótszy. Z pozycji osiągniętej po 9 skokach nie próbujemy skakać dalej. Jeśli kolejka się opróżni, zwracamy 0.

## Przykład

Dla `[6, 2, 2, 9]` startujemy z indeksu 0. Możemy skoczyć na pozycję 2 lub 3. Z pozycji 2 nie da się wykonać żadnego skoku, a z pozycji 3 można skoczyć o 3 w lewo i wrócić na 0. Wynik to 2.

## Koszt przeszukiwania wszerz

Niech `n` oznacza liczbę pól, `b` maksymalną liczbę legalnych skoków z jednego pola, a `F` maksymalny koszt wyznaczenia skoków z jednego pola. Przetwarzamy każde osiągnięte pole najwyżej raz. Czas jest ograniczony przez `O(n(F + b))`, a pamięć dodatkowa przez `O(n)`.

Przy wyznaczaniu skoków sprawdzamy dzielniki co najwyżej do mniejszej z dwóch granic, czyli pierwiastka z liczby na polu oraz odległości do brzegu w kierunku skoku. Usunięcie powtórzeń czynników może wymagać dodatkowych dzieleń. Każde takie dzielenie zmniejsza rozkładaną liczbę przynajmniej dwukrotnie.

## Kod rozwiązania

```python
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
```

[Implementacja w Pythonie](solution.py)

## Rozwiązanie rekurencyjne — kolejne limity skoków

Korzystamy z tej samej funkcji `prime_steps`, zdefiniowanej w bloku powyżej. Najpierw pytamy, czy da się wrócić w jednym skoku, potem w dwóch i tak dalej aż do dziewięciu. W rekurencji `search(index, remaining)` sprawdza, czy da się wrócić z danego pola w **dokładnie** tylu skokach. Przy zerowym limicie porównujemy bieżący indeks ze startem. W każdym innym przypadku próbujemy kolejnych legalnych skoków i zmniejszamy limit.

```python
def cycle(values, start):
    def search(index, remaining):
        if remaining == 0:
            return index == start

        number = values[index]
        if number % 2 == 0:
            direction = 1
            max_step = len(values) - 1 - index
        else:
            direction = -1
            max_step = index

        for step in prime_steps(number, max_step):
            target = index + direction * step
            if search(target, remaining - 1):
                return True

        return False

    for limit in range(1, 10):
        if search(start, limit):
            return limit

    return 0
```

Pierwszy udany limit jest długością najkrótszego cyklu. To samo pole może pojawić się w kilku gałęziach i za każdym razem ponownie wyznaczamy z niego skoki. Dla granicy `k` skoków i `b ≥ 2` czas jest ograniczony przez `O(bᵏ(F + b))`, a stos zajmuje `O(k)` poziomów. Tu `k = 9`. Gdy każde pole ma co najwyżej jeden następnik, sprawdzenie kolejnych limitów wymaga do `O(k²(F + 1))` czasu. Kolejka oszczędza powtórne obliczenia kosztem zapamiętania odwiedzonych pól.
