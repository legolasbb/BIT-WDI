# Zadanie 2. Dwie wieże

Na szachownicy każde pole ma przypisaną liczbę punktów. Chcemy ustawić na niej dwie wieże tak, aby zdobyć jak najwięcej punktów z pól znajdujących się w ich zasięgu.

Napisz funkcję `dwie_wieze(board)`.

## Wejście

`board` to kwadratowa lista dwuwymiarowa o wymiarach `n × n`, gdzie `n >= 2`. Na każdym polu znajduje się liczba całkowita, która może być dodatnia, ujemna lub równa zeru.

Obowiązują następujące zasady:

- Wieże należy ustawić na dwóch różnych polach.
- Każda wieża ma w zasięgu cały swój wiersz i całą swoją kolumnę. Wieże nie blokują sobie zasięgu.
- Pole znajdujące się w zasięgu obu wież liczy się do sumy tylko raz.
- Punkty z pól zajętych przez wieże nie liczą się do sumy, nawet jeśli te pola są w zasięgu drugiej wieży.

## Wyjście

Funkcja ma zwrócić krotkę `(r1, c1, r2, c2)` opisującą położenia obu wież, dla których suma punktów w ich zasięgu jest największa. Indeksy wierszy i kolumn zaczynają się od zera.

Za pierwszą wieżę uznaj tę, której para współrzędnych `(wiersz, kolumna)` jest mniejsza: porównujemy najpierw wiersze, a przy równych wierszach kolumny. Jeśli istnieje kilka najlepszych ustawień, zwróć najmniejszą z opisujących je krotek (porównuj kolejne elementy od lewej do prawej).

Nie modyfikuj listy wejściowej.

## Przykłady

```python
dwie_wieze([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])  # (0, 0, 1, 1)
```

Wieże stoją na polach o wartościach 1 i 5. Zdobywamy punkty z sześciu pól: 2, 3, 4, 6, 7, 8. Ich suma wynosi 30.

```python
dwie_wieze([
    [-1, -2],
    [-3, -4],
])  # (1, 0, 1, 1)
```

Wieże stoją w dolnym wierszu. Zdobywamy -1 oraz -2 punkty, czyli łącznie -3. To najlepszy możliwy wynik, mimo że jest ujemny.

## Testy

Uruchom testy z głównego katalogu repozytorium.

```bash
python -m pytest zaj2/dwie-wieze
```
