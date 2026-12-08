# Zadanie 3. Uszkodzone sudoku — opracowanie

## 1. Rozbicie problemu

Plansza jest wypełniona cyframi od 1 do 9. Nie rozwiązujemy sudoku od początku. Wiemy, że zamieniono dokładnie dwie różne wartości, a istnieje dokładnie jedna para pól, której ponowna zamiana naprawia całą planszę.

Wystarczy rozdzielić zadanie na dwa mniejsze problemy:

1. Sprawdzanie, czy pełna plansza jest poprawnym sudoku.
2. Sprawdzanie kolejnych par zamienionych pól.

Poprawne sudoku ma dziewięć poprawnych wierszy, dziewięć poprawnych kolumn i dziewięć poprawnych bloków 3 × 3. W każdej takiej grupie jest dokładnie dziewięć wartości, każda z zakresu 1–9. Wystarczy więc sprawdzić, czy żadna cyfra się nie powtarza.

## 2. Rozwiązanie proste — brute-force

### Sprawdzanie planszy

Funkcja `is_group_valid` korzysta z listy dziesięciu znaczników. Każda cyfra od 1 do 9 ma osobny znacznik, a indeks 0 pozostaje nieużywany. Jeśli znacznik napotkanej cyfry był już ustawiony, cyfra się powtarza.

Sprawdzenie wierszy jest proste — mamy już gotowe listy. W kolumnie zmienia się indeks wiersza, a indeks kolumny pozostaje stały. Początki bloków 3 × 3 znajdują się na współrzędnych wybranych spośród 0, 3 i 6:

```text
(0,0) | (0,3) | (0,6)
------+-------+------
(3,0) | (3,3) | (3,6)
------+-------+------
(6,0) | (6,3) | (6,6)
```

Dla każdego bloku przechodzimy po trzech kolejnych wierszach i trzech kolejnych kolumnach.

### Szukanie pary

Numerujemy 81 pól wierszami, tak jak w zadaniu o wieżach. Istnieje 81 · 80 / 2 = 3240 różnych nieuporządkowanych par. Dla każdej:

- Pomijamy zamianę dwóch identycznych liczb, bo niczego nie zmieni.
- Zamieniamy wartości pól, sprawdzamy całą planszę i ponownie je zamieniamy, aby przywrócić stan wejściowy.
- Jeśli sprawdzenie dało wynik pozytywny, zwracamy współrzędne.

```python
def is_group_valid(values):
    seen = [False] * 10

    for value in values:
        if seen[value]:
            return False
        seen[value] = True

    return True


def is_board_valid(board):
    for row in range(9):
        if not is_group_valid(board[row]):
            return False

    for col in range(9):
        values = [board[row][col] for row in range(9)]
        if not is_group_valid(values):
            return False

    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            values = []
            for row in range(block_row, block_row + 3):
                for col in range(block_col, block_col + 3):
                    values.append(board[row][col])

            if not is_group_valid(values):
                return False

    return True


def uszkodzone_sudoku(board):
    for first in range(81):
        r1, c1 = first // 9, first % 9

        for second in range(first + 1, 81):
            r2, c2 = second // 9, second % 9

            if board[r1][c1] == board[r2][c2]:
                continue

            board[r1][c1], board[r2][c2] = board[r2][c2], board[r1][c1]
            valid = is_board_valid(board)
            board[r1][c1], board[r2][c2] = board[r2][c2], board[r1][c1]

            if valid:
                return r1, c1, r2, c2
```

### Dlaczego działa?

Każda niewłaściwa para jest odrzucana przez sprawdzenie co najmniej jednej niepoprawnej grupy, a właściwa para sprawia, że wszystkie grupy są poprawne. Z gwarancji istnienia i jednoznaczności rozwiązania wynika, że trafimy na dokładnie jedną naprawiającą parę.

Przywrócenie wartości musi nastąpić **przed** `return`, również po udanej próbie. W przeciwnym razie funkcja zmieniłaby tablicę wejściową wbrew treści zadania.

## 3. Rozwiązanie szybsze — zawężenie zbioru kandydatów

Możemy wykorzystać informację, że zamieniono tylko dwie różne cyfry w uprzednio poprawnym sudoku.

- Jeśli pola są w różnych wierszach, dokładnie dwa wiersze stają się niepoprawne. Każdy traci jedną cyfrę i zyskuje inną, która już w nim występowała.
- Jeśli pola są w tym samym wierszu, wszystkie wiersze pozostają poprawne.
- Analogiczne zależności zachodzą dla kolumn.

Wystarczy najpierw znaleźć niepoprawne wiersze i kolumny.

| Niepoprawne wiersze | Niepoprawne kolumny | Kandydaci |
|---:|---:|---|
| 0 | 2 | W każdym wierszu jedna para pól w tych dwóch kolumnach (9 par). |
| 2 | 0 | W każdej kolumnie jedna para pól w tych dwóch wierszach (9 par). |
| 2 | 2 | Dwie pary na przecięciach tych wierszy i kolumn. |

Inne przypadki nie wystąpią na poprawnym wejściu. Znalezienie podejrzanych wierszy i kolumn nie zwalnia nas ze sprawdzenia bloków 3 × 3.

### Kod

Poniższa wersja korzysta z funkcji `is_group_valid` i `is_board_valid` z poprzedniego rozwiązania. Zastępujemy tylko główną funkcję:

```python
def uszkodzone_sudoku(board):
    bad_rows = []
    bad_cols = []

    for row in range(9):
        if not is_group_valid(board[row]):
            bad_rows.append(row)

    for col in range(9):
        values = [board[row][col] for row in range(9)]

        if not is_group_valid(values):
            bad_cols.append(col)

    candidates = []

    if len(bad_rows) == 0:
        c1, c2 = bad_cols
        for row in range(9):
            candidates.append((row, c1, row, c2))
    elif len(bad_cols) == 0:
        r1, r2 = bad_rows
        for col in range(9):
            candidates.append((r1, col, r2, col))
    else:
        r1, r2 = bad_rows
        c1, c2 = bad_cols
        candidates.append((r1, c1, r2, c2))
        candidates.append((r1, c2, r2, c1))

    for r1, c1, r2, c2 in candidates:
        board[r1][c1], board[r2][c2] = board[r2][c2], board[r1][c1]
        valid = is_board_valid(board)
        board[r1][c1], board[r2][c2] = board[r2][c2], board[r1][c1]

        if valid:
            return r1, c1, r2, c2
```

Dla przykładu z treści niepoprawne są tylko kolumny 0 i 1. Rozpatrujemy zatem pary (0, 0, 0, 1), (1, 0, 1, 1), ..., (8, 0, 8, 1). Pierwsza zamiana przywraca wszystkie zasady sudoku.

## 4. Złożoność

Rozmiar sudoku w zadaniu jest stały (9 × 9), więc praktyczniej porównać liczbę prób, a nie zapisywać O(1) dla obu metod.

| Rozwiązanie | Najwyżej tyle par | Koszt sprawdzenia pary |
|---|---:|---|
| Brute-force | 3240 | Sprawdzenie do 27 grup po 9 pól |
| Zawężenie kandydatów | 9 | Sprawdzenie do 27 grup po 9 pól |

Dla uogólnionej planszy n × n, gdzie n = k² i bloki mają rozmiar k × k:

- Pełna walidacja kosztowałaby O(n²) czasu i O(n) dodatkowej pamięci.
- Brute-force rozpatruje O(n⁴) par, czyli ma czas **O(n⁶)**.
- Wstępna analiza wierszy i kolumn ogranicza liczbę par do O(n); czas wynosi więc **O(n³)**.
- Oba rozwiązania wykorzystują O(n) dodatkowej pamięci przy uogólnieniu (listy znaczników, wartości grupy i ewentualnie lista kandydatów).

**Rozwiązanie brute-force jest wystarczające na potrzeby zajęć.** Drugi wariant pokazuje, że wykorzystanie gwarancji z treści pozwala uniknąć tysięcy prób, bez zmiany funkcji sprawdzającej planszę.

## 5. Najczęstsze błędy

- Sprawdzanie tylko wierszy — zamiana w obrębie wiersza nie zmienia jego zestawu cyfr.
- Sprawdzanie tylko wierszy i kolumn — bloki także są częścią definicji sudoku.
- Mylenie położenia bloku z jego rozmiarem.
- Brak przywrócenia wartości po próbie, również gdy udało się naprawić planszę.
- Sprawdzanie każdej grupy przez porównanie samej sumy z 45 — identyczna suma nie gwarantuje braku powtórzeń.

## 6. Sprawdzenie

Wklej rozwiązanie brute-force wraz z obiema funkcjami pomocniczymi do `uszkodzone_sudoku.py` i uruchom:

```bash
python -m pytest zaj2/uszkodzone-sudoku
```

Możesz następnie zastąpić główną funkcję wersją zawężającą kandydatów i ponownie uruchomić te same testy.
