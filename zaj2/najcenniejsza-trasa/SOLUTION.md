# Zadanie 4. Najcenniejsza trasa — opracowanie

Zadanie dodatkowe.

## 1. Analiza problemu

Robot rozpoczyna w polu (0, 0) i musi dotrzeć do pola (rows − 1, cols − 1). Może wykonać tylko ruch w prawo albo w dół o jedno pole. Każda dopuszczalna trasa ma dokładnie rows − 1 ruchów w dół oraz cols − 1 ruchów w prawo.

Liczymy sumę wartości pól na trasie, uwzględniając oba końce. Zwracamy sumę, a nie sam przebieg trasy.

### Dlaczego wybieranie większego sąsiada nie wystarcza?

Rozpatrzmy planszę:

```text
  0    9  -50
  1  -50  -50
100  100    1
```

W pierwszym kroku większą wartość (9) ma pole po prawej stronie. Jednak najlepsza trasa zaczyna się od ruchu w dół: przechodzi przez 0, 1, 100, 100, 1, dając sumę 202.

Decyzja korzystna lokalnie nie musi być korzystna dla całej trasy. Algorytm zachłanny nie gwarantuje więc poprawnego wyniku.

## 2. Rozwiązanie — programowanie dynamiczne

### Kluczowa obserwacja

Jeżeli dwie trasy docierają do tego samego pola, ich dalsze możliwości są identyczne. Nie ma znaczenia, jak dotarliśmy do tego pola, a jedynie ile punktów udało się zebrać. Możemy zapamiętać **tylko najlepszą sumę dla każdego pola**.

Tworzymy tablicę pomocniczą `dp`, w której `dp[row][col]` oznacza największą sumę od pola startowego do pola (row, col).

Do pola możemy dotrzeć tylko z góry albo z lewej strony:

```text
              z góry
                 |
                 v
  z lewej --> [row, col]
```

Jeżeli obie możliwości istnieją, wybieramy lepszą dotychczasową sumę i dodajemy wartość bieżącego pola:

```text
dp[row][col] = max(dp[row - 1][col], dp[row][col - 1])
               + board[row][col]
```

### Przypadki brzegowe

- Pole startowe: `dp[0][0] = board[0][0]`.
- Pierwszy wiersz: można do niego dotrzeć wyłącznie z lewej strony.
- Pierwsza kolumna: można do niej dotrzeć wyłącznie z góry.

Nie możemy dla brakującego poprzednika przyjąć sumy 0. Przy wartościach ujemnych oznaczałoby to możliwość rozpoczęcia trasy w środku planszy.

### Kod

```python
def najcenniejsza_trasa(board):
    rows = len(board)
    cols = len(board[0])
    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = board[0][0]

    for row in range(1, rows):
        dp[row][0] = dp[row - 1][0] + board[row][0]

    for col in range(1, cols):
        dp[0][col] = dp[0][col - 1] + board[0][col]

    for row in range(1, rows):
        for col in range(1, cols):
            dp[row][col] = max(dp[row - 1][col], dp[row][col - 1]) + board[row][col]

    return dp[rows - 1][cols - 1]
```

Najpierw wypełniamy pierwszy wiersz i pierwszą kolumnę. Następnie przechodzimy po pozostałych polach w kolejności wierszami. Gdy odczytujemy sumę z góry oraz z lewej, obie zostały już wcześniej obliczone.

### Przykład krok po kroku

Plansza z treści:

```text
2  3  1  8
1  9  2  1
3  6  5  2
4  1  7  3
```

Najpierw wypełniamy krawędzie:

```text
 2   5   6  14
 3   -   -   -
 6   -   -   -
10   -   -   -
```

Następnie pole (1, 1) otrzymuje max(5, 3) + 9 = 14. Pole (1, 2) otrzymuje max(6, 14) + 2 = 16. Kontynuujemy w ten sposób, aż powstanie cała tablica:

```text
 2   5   6  14
 3  14  16  17
 6  20  25  27
10  21  32  35
```

Odpowiedź odczytujemy z prawego dolnego rogu: 35.

### Dlaczego działa?

Dla pola startowego wynik jest oczywisty. W pierwszym wierszu i pierwszej kolumnie istnieje tylko jedna dopuszczalna trasa. Dla pozostałych pól każda możliwa trasa musi w ostatnim kroku przejść przez sąsiada z góry lub z lewej. Jeśli znamy najlepsze sumy dla obu poprzedników, wybór większej i dodanie bieżącej wartości daje najlepszą możliwą sumę dla rozpatrywanego pola.

Przechodząc wierszami, rozpatrujemy każde pole po jego poprzednikach. Zatem wszystkie zapisane sumy są poprawne, w szczególności suma w polu końcowym.

### Złożoność

- Czas: **O(rows · cols)**, czyli O(n²) dla planszy n × n.
- Pamięć dodatkowa: **O(rows · cols)** na tablicę pomocniczą.

Można jeszcze zmniejszyć pamięć dodatkową do O(cols), ponieważ przy przetwarzaniu kolejnego wiersza potrzebujemy tylko poprzedniego wiersza i bieżącej wartości z lewej strony. Na tych zajęciach pozostajemy przy bardziej czytelnej wersji dwuwymiarowej.

Do analogicznego problemu wrócimy podczas zajęć z rekurencji.

## 3. Przypadki brzegowe

| Plansza | Wynik | Powód |
|---|---:|---|
| `[[7]]` | 7 | Start jest jednocześnie metą. |
| `[[5, -8, 2, 3]]` | 2 | Jedyna możliwa trasa. |
| `[[-1, -2], [-5, -3]]` | −6 | Wybieramy największą sumę także wtedy, gdy jest ujemna. |
| `[[1, -100], [-100, 1]]` | −98 | Nie można ominąć drogiego pola ruchem po przekątnej. |

Wklej powyższą implementację do `najcenniejsza_trasa.py` i uruchom:

```bash
python -m pytest zaj2/najcenniejsza-trasa
```
