# Zadanie 3. Uszkodzone sudoku

W poprawnie rozwiązanym sudoku ktoś zamienił ze sobą dwie różne liczby. Plansza przestała spełniać zasady gry. Twoim zadaniem jest wskazanie pól, których ponowna zamiana przywróci poprawność całej planszy.

Napisz funkcję `uszkodzone_sudoku(board)`.

## Wejście

- `board` — lista dziewięciu list po dziewięć elementów. Każdy element jest liczbą całkowitą od 1 do 9.
- W poprawnym sudoku każda liczba od 1 do 9 występuje dokładnie raz w każdym wierszu, w każdej kolumnie i w każdym z dziewięciu bloków o wymiarach 3 × 3. Bloki są rozłączne, a plansza jest nimi wypełniona w całości.
- Plansza wejściowa powstała przez zamianę wartości dwóch pól poprawnego sudoku. Gwarantujemy, że jest niepoprawna i istnieje dokładnie jedna para pól, których zamiana ją naprawi.

Zamienione pola mogą znajdować się w tym samym wierszu, w tej samej kolumnie lub w tym samym bloku. Mogą także leżeć w różnych wierszach, kolumnach i blokach.

## Wyjście

Zwróć krotkę `(r1, c1, r2, c2)`, gdzie `(r1, c1)` i `(r2, c2)` to współrzędne zamienionych pól (wiersz, kolumna). Indeksy zaczynają się od 0.

Jako pierwsze podaj pole leżące w wierszu o mniejszym indeksie. Jeżeli oba pola leżą w tym samym wierszu, zacznij od pola o mniejszym indeksie kolumny.

Po zakończeniu działania funkcji plansza musi pozostać niezmieniona.

## Przykład

**Wejście**

```python
board = [
    [3, 5, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]
```

**Wyjście**

```text
(0, 0, 0, 1)
```

W pierwszym wierszu zamieniono miejscami liczby 3 i 5. Sam wiersz i jego bloki nadal spełniają zasady sudoku, ale dwie pierwsze kolumny już nie. Ponowna zamiana tych pól naprawi planszę.

## Testy

Uruchom testy z głównego katalogu repozytorium.

```bash
python -m pytest zaj2/uszkodzone-sudoku
```
