# Zadanie 2. Dwie wieże — opracowanie

## 1. Co trzeba zauważyć?

Wieże stoją na dwóch różnych polach planszy n × n. Liczymy sumę wartości pól znajdujących się w wybranych wierszach lub kolumnach, przy czym każde pole liczymy tylko raz, a oba pola zajęte przez wieże pomijamy.

Mamy n² możliwych pól dla pierwszej wieży i n² − 1 dla drugiej. Zamiana kolejności wież nie zmienia ustawienia. Najprościej wybrać współrzędne obu wież za pomocą czterech pętli i pominąć pary, dla których `(r1, c1) >= (r2, c2)`. Porównanie krotek przebiega kolejno według wiersza, a potem kolumny. Dzięki temu nie ustawiamy dwóch wież na jednym polu ani nie sprawdzamy tego samego ustawienia dwa razy.

## 2. Rozwiązanie proste — brute-force

Dla każdej pary pól sprawdzamy całą planszę. Najpierw pomijamy oba pola zajęte przez wieże, a potem dodajemy wartość pola, jeżeli leży w co najmniej jednym z wybranych wierszy lub kolumn. Jeden warunek z użyciem `or` wystarcza; nie dodajemy wartości osobno dla każdej wieży.

```python
def dwie_wieze(board):
    n = len(board)
    best_score = None
    best_position = None

    for r1 in range(n):
        for c1 in range(n):
            for r2 in range(n):
                for c2 in range(n):
                    if (r1, c1) >= (r2, c2):
                        continue

                    score = 0

                    for row in range(n):
                        for col in range(n):
                            if (row, col) == (r1, c1) or (row, col) == (r2, c2):
                                continue

                            if row == r1 or row == r2 or col == c1 or col == c2:
                                score += board[row][col]

                    if best_score is None or score > best_score:
                        best_score = score
                        best_position = (r1, c1, r2, c2)

    return best_position
```

### Dlaczego działa?

Każde dopuszczalne ustawienie pojawia się dokładnie raz, a dwa warunki w pętli wewnętrznej sprawiają, że każde szachowane pole niezajęte przez wieże jest doliczane dokładnie raz. Zapamiętujemy najlepszą sumę oraz przypisane do niej pozycje.

Dzięki kolejności sprawdzania i ścisłemu porównaniu `score > best_score` poprawnie rozstrzygamy remisy. Początkowe `None` pozwala wybrać również ustawienie, dla którego suma jest ujemna.

### Złożoność

- Czas: **O(n⁶)** — O(n⁴) par wież, każda wymaga przejrzenia O(n²) pól.
- Pamięć dodatkowa: **O(1)**.

To rozwiązanie stanowi dobry punkt wyjścia. Jeśli dla każdej pary przechodzimy wyłącznie po wybranych wierszach i kolumnach, pilnując powtórzeń, możemy uzyskać O(n⁵).

### Alternatywa — numerowanie pól

Zamiast czterech pętli możemy ponumerować pola od 0 do n² − 1. Numer pola oznacza jego pozycję w tablicy odczytywanej wierszami. Współrzędne odzyskujemy za pomocą dzielenia całkowitego i reszty z dzielenia:

```python
for first in range(n * n):
    r1, c1 = first // n, first % n

    for second in range(first + 1, n * n):
        r2, c2 = second // n, second % n
        # Tutaj oceniamy ustawienie wież.
```

Oba sposoby generują te same dopuszczalne pary w tej samej kolejności. Cztery pętle są bardziej bezpośrednie, a numerowanie pól pozwala uniknąć dodatkowego warunku i zmniejsza zagnieżdżenie kodu. Oba warianty mają tę samą złożoność asymptotyczną O(n⁴) dla generowania ustawień. W szybszym rozwiązaniu poniżej korzystamy z numerowania pól.

## 3. Rozwiązanie szybsze — wcześniejsze obliczanie sum

Zamiast dla każdej pary ponownie sumować wiersze i kolumny, obliczamy je raz na początku. Mamy dwie jednowymiarowe listy:

- `row_sums[row]` — suma wszystkich wartości w wierszu,
- `col_sums[col]` — suma wszystkich wartości w kolumnie.

Dla danego ustawienia dodajemy sumy **różnych** wybranych wierszy i **różnych** wybranych kolumn. Najwyżej dwa wiersze i dwie kolumny.

Pojawia się jednak problem: pole leżące na skrzyżowaniu wybranego wiersza i wybranej kolumny zostało policzone po dwa razy. Musimy je raz odjąć. Następnie odejmujemy jeszcze wartości obu pól zajętych przez wieże, ponieważ każde z nich pozostaje w sumie dokładnie raz.

### Przykład

```text
       0   1   2
   0   1   2   3
   1   4   5   6
   2   7   8   9
```

Ustawmy wieże na (0, 0) oraz (1, 1).

| Krok | Obliczenie | Suma |
|---|---|---:|
| Wybrane wiersze 0 i 1 | (1 + 2 + 3) + (4 + 5 + 6) | 21 |
| Wybrane kolumny 0 i 1 | + (1 + 4 + 7) + (2 + 5 + 8) | 48 |
| Odjęcie czterech przecięć | − (1 + 2 + 4 + 5) | 36 |
| Odjęcie pól wież | − (1 + 5) | 30 |

Zasięgi zawierają wartości 2, 3, 4, 6, 7 i 8. Ich suma faktycznie wynosi 30.

### Kod

```python
def dwie_wieze(board):
    n = len(board)
    row_sums = [0] * n
    col_sums = [0] * n

    for row in range(n):
        for col in range(n):
            row_sums[row] += board[row][col]
            col_sums[col] += board[row][col]

    best_score = None
    best_position = None

    for first in range(n * n):
        r1, c1 = first // n, first % n

        for second in range(first + 1, n * n):
            r2, c2 = second // n, second % n

            selected_rows = [r1]
            selected_cols = [c1]

            if r2 != r1:
                selected_rows.append(r2)
            if c2 != c1:
                selected_cols.append(c2)

            score = 0

            for row in selected_rows:
                score += row_sums[row]
            for col in selected_cols:
                score += col_sums[col]

            # Pola na przecięciach wybranych wierszy i kolumn
            # zostały policzone po dwa razy.
            for row in selected_rows:
                for col in selected_cols:
                    score -= board[row][col]

            # Pól zajętych przez wieże nie wliczamy do wyniku.
            score -= board[r1][c1] + board[r2][c2]

            if best_score is None or score > best_score:
                best_score = score
                best_position = (r1, c1, r2, c2)

    return best_position
```

Jeżeli wieże stoją w tym samym wierszu, `selected_rows` zawiera tylko jeden indeks. Analogicznie postępujemy z kolumnami. Dzięki temu reguła odejmowania przecięć działa dla każdego ustawienia bez osobnego rozpisywania wielu przypadków.

### Dlaczego działa?

Pole w wybranym wierszu, ale poza wybranymi kolumnami, zostaje policzone raz. To samo dotyczy pola w wybranej kolumnie, ale poza wybranymi wierszami. Pole na przecięciu liczymy dwa razy, po czym odejmujemy je dokładnie raz. Pozostałe pola mają wkład zerowy. Po odjęciu obu zajętych pól otrzymujemy dokładnie sumę z definicji zadania.

Ponieważ nadal sprawdzamy wszystkie pary, zmieniliśmy sposób oceny ustawienia, a nie zbiór rozpatrywanych rozwiązań.

### Złożoność

- Obliczenie sum wierszy i kolumn: O(n²).
- Ocena pojedynczego ustawienia: O(1), ponieważ wybieramy najwyżej dwa wiersze, dwie kolumny i cztery przecięcia.
- Łączny czas: **O(n⁴)**.
- Pamięć dodatkowa: **O(n)** na dwie listy sum.

## 4. Przypadki brzegowe

- Wieże w tym samym wierszu lub tej samej kolumnie — nie wolno dodać tej sumy dwa razy.
- Wieże w różnych wierszach i kolumnach — odejmujemy wszystkie cztery przecięcia, a następnie oba zajęte pola.
- Wartości ujemne — nie można przyjąć, że najlepsza suma jest co najmniej 0; nie można też wykluczyć ustawień wież w tym samym wierszu lub kolumnie.
- Remisy, np. plansza złożona z samych zer — zwracamy pierwszą dopuszczalną krotkę, czyli `(0, 0, 0, 1)`.

## 5. Porównanie

| Rozwiązanie | Czas | Pamięć dodatkowa |
|---|---|---|
| Brute-force z przeglądaniem całej planszy | O(n⁶) | O(1) |
| Brute-force z przechodzeniem tylko po wybranych liniach | O(n⁵) | O(1) |
| Sumy wierszy i kolumn obliczone wcześniej | O(n⁴) | O(n) |

Każdą z przedstawionych implementacji można wkleić do `dwie_wieze.py` i sprawdzić:

```bash
python -m pytest zaj2/dwie-wieze
```
