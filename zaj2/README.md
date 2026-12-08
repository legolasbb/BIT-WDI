# Zajęcia 2. Tablice dwuwymiarowe

Na tych zajęciach poćwiczysz poruszanie się po tablicach dwuwymiarowych, sprawdzanie sąsiedztwa pól, rozpatrywanie wielu możliwych ustawień oraz sprawdzanie warunków dotyczących wierszy, kolumn i fragmentów tablicy. Przed napisaniem kodu przejdź przez mały przykład na kartce.

## Kolejność zadań

1. [Najlepsza lokalizacja](najlepsza-lokalizacja/tresc.md) — szukanie pola o największej sumie wartości sąsiadów (10–15 min).
2. [Dwie wieże](dwie-wieze/tresc.md) — wybieranie ustawienia dwóch wież maksymalizującego sumę wartości szachowanych pól (20–25 min).
3. [Uszkodzone sudoku](uszkodzone-sudoku/tresc.md) — szukanie dwóch zamienionych pól, których zamiana przywróci poprawność planszy (25–30 min).
4. **Zadanie dodatkowe** — [Najcenniejsza trasa](najcenniejsza-trasa/tresc.md). Możesz rozwiązać je po zajęciach (25–30 min). Do tego problemu wrócimy również podczas zajęć z rekurencji.

Na powtórkę przeznaczymy około 10 minut, a pozostały czas na omówienie rozwiązań i pytania.

## Krótka powtórka

### Wiersze i kolumny

Tablicę dwuwymiarową reprezentujemy jako listę list. W prostokątnej tablicy każdy wiersz ma tyle samo elementów. Pierwszy indeks oznacza wiersz, drugi kolumnę; oba zaczynają się od zera.

```python
T = [[2, 5, 1],
     [4, 3, 8]]

T[1][2]      # 8
len(T)       # 2 wiersze
len(T[0])    # 3 kolumny
```

Aby przejść po wszystkich polach niepustej prostokątnej tablicy, możemy użyć dwóch pętli:

```python
for row in range(len(T)):
    for col in range(len(T[0])):
        print(row, col, T[row][col])
```

Zastanów się, czym różni się przechodzenie po wierszu od przechodzenia po kolumnie. Który indeks pozostaje stały w każdym przypadku?

### Sąsiedzi i granice tablicy

Pole `(row, col)` ma sąsiada z prawej strony `(row, col + 1)`, a po skosie w dół i w lewo `(row + 1, col - 1)`. Nie każde takie pole istnieje. Przed odczytaniem pola sprawdź, czy jego indeksy należą do odpowiednich zakresów:

```python
0 <= row < len(T) and 0 <= col < len(T[0])
```

W Pythonie indeks `-1` oznacza ostatni element listy, dlatego samo sprawdzanie górnej granicy nie wystarcza.

### Tworzenie i kopiowanie tablic

Każdy wiersz tablicy pomocniczej powinien być osobną listą:

```python
A = [[0 for col in range(3)] for row in range(2)]
B = [row[:] for row in T]
```

W konstrukcji `[[0] * 3] * 2` oba wiersze wskazują na tę samą listę. Zmiana jednego pola zmieni więc również pole w drugim wierszu. Podobnie `T[:]` kopiuje tylko zewnętrzną listę, nie jej wiersze.

### Rozpatrywanie możliwości

Rozwiązanie siłowe (brute-force) polega na sprawdzeniu wszystkich dopuszczalnych możliwości. Przy szukaniu dwóch pól warto zastanowić się, czy para pól w odwrotnej kolejności oznacza nową możliwość. Jeśli na próbę modyfikujesz tablicę, pamiętaj o przywróceniu jej stanu przed następną próbą.

## Sprawdzanie rozwiązań

Uzupełnij funkcję w folderze wybranego zadania i uruchom testy z głównego katalogu repozytorium:

```bash
python -m pytest zaj2/najlepsza-lokalizacja
```

Aby uruchomić testy wszystkich czterech zadań:

```bash
python -m pytest zaj2
```

Możesz także uruchomić plik zadania bezpośrednio w PyCharmie.
