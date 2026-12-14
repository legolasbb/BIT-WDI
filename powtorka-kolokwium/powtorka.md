# Powtórka przed kolokwium z WDI

## Pętle i listy jednowymiarowe

- **Wartości czy indeksy?** `for value in values` daje wartości, `for index in range(len(values))` daje indeksy, a `enumerate(values)` daje pary indeks–wartość. `range(start, stop, step)` nie obejmuje `stop`. Na przykład `range(4, 1, -1)` daje 4, 3, 2.
- **Sterowanie pętlą.** `while` sprawdza warunek przed każdym krokiem. W środku aktualizuj stan, od którego zależy zakończenie. `continue` przechodzi do następnej iteracji, `break` kończy najbliższą pętlę, a `return` kończy funkcję.
- **Tworzenie i odczyt.** `[]` daje pustą listę, `[0] * n` daje listę zer, a `append` dopisuje element. Zapis `values[left:right]` tworzy płytką kopię fragmentu bez pozycji `right`. `values[::-1]` tworzy odwróconą listę. Aby zmienić element, przypisz `values[index] = value`.
- **Sąsiedzi.** Przed odczytem sprawdź `0 <= index < len(values)`, bo `-1` oznacza ostatni element. W niepustej liście cyklicznej `(index + 1) % len(values)` zawija indeks do początku.
- **Stan pętli.** Pamiętaj bieżącą sumę lub długość i najlepszy wynik. Nowy fragment może wymagać wyzerowania bieżącej sumy. Długość rosnącego fragmentu po przerwaniu wzrostu ustaw na 1, bo bieżący element zaczyna kolejny fragment. Przy aktualizacji maksimum przez `score > best` remis wygrywa wcześniejszy kandydat. Gdy wynik może być ujemny, zacznij od pierwszego poprawnego kandydata.
- **Dwa wskaźniki.** W przesuwanym oknie dodaj element z prawej, a po przekroczeniu limitu zdejmuj elementy z lewej. Oba indeksy przesuwają się tylko w prawo, więc przejście trwa `O(n)`. W *Równych bilansach* rozszerzasz fragment o mniejszej sumie. Oba przykłady korzystają z dodatniości danych. Przy liczbach ujemnych dodanie elementu może zmniejszyć sumę.

## Tablice dwu- i wielowymiarowe

- **Tworzenie.** `board = [[0] * cols for _ in range(rows)]` tworzy osobne wiersze. `[[0] * cols] * rows` współdzieli jeden wiersz.
- **Odczyt i iteracja.** `board[row][col]` wybiera pole. W prostokątnej niepustej tablicy wymiary to `len(board)` i `len(board[0])`. Sprawdź obie granice przed odczytem sąsiada. Przechodząc po kolumnie, zmieniasz wiersz. Na przekątnych kwadratowej tablicy indeksy to `(i, i)` i `(i, n - 1 - i)`. Blok wycinasz, wybierając zakres wierszy i robiąc slicing kolumn w każdym z nich. Kolejny wymiar dodaje kolejny indeks, np. `grid[layer][row][col]`.
- **Kopiowanie.** `other = board` daje drugą nazwę tej samej tablicy. `copy.copy(board)`, `board.copy()` i `board[:]` kopiują zewnętrzną listę i współdzielą wiersze. Dla tablicy liczb użyj `[row[:] for row in board]`. `copy.deepcopy(board)` kopiuje także zagnieżdżone listy.
- **Typowe zadania.** Skanuj całe wiersze i kolumny, jak w *Mostach między wyspami*. Oblicz raz wielokrotnie używane sumy, jak w *Dwóch wieżach*. Po zmianie planszy na próbę przywróć jej stan przed kolejną próbą.

## Rekurencja

1. **Stan.** Co dokładnie zwraca jedno wywołanie? Do szukania trasy możesz potrzebować położenia i liczby pozostałych ruchów.
2. **Przypadek bazowy.** Dla jakich danych wynik znasz od razu? Suma pustego pudełka wynosi 0.
3. **Mniejszy problem.** Co zmniejszasz w każdym kroku? W pudełkach schodzisz do wewnętrznej listy. W zadaniu z odważnikami przechodzisz do kolejnego indeksu po decyzji „weź” albo „pomiń”.
4. **Złożenie wyniku.** Dodaj sumy podproblemów, wybierz minimum albo zakończ po pierwszym sukcesie, jeśli pytanie brzmi „czy istnieje?”. Przy pytaniu o najkrótszą trasę porównaj długości dopuszczalnych dróg. Jeśli gałęzie współdzielą listę i używasz `append`, po powrocie użyj `pop`.

## Narzędzia kolokwialne

| Narzędzie | Co zapamiętać |
| --- | --- |
| **Pierwszość** | Liczby mniejsze od 2 odpadają. Szukaj dzielnika od 2, dopóki `d * d <= n`. |
| **Rozkład na czynniki** | Gdy `d` dzieli `n`, dziel przez `d` tyle razy, ile się da. Na końcu pozostała liczba większa od 1 jest czynnikiem pierwszym. Zbiór usuwa powtórzenia. Przy skokach odrzuć czynnik równy danej liczbie. |
| **Dzielniki i NWD** | Dzielniki występują w parach `d` i `n // d`. Przy dzielnikach właściwych pomiń `n`. W algorytmie Euklidesa powtarzaj `a, b = b, a % b`, aż `b == 0`. NWD równy 1 oznacza względną pierwszość. |
| **Cyfry i podstawy** | Dla liczby nieujemnej `n % base` daje ostatnią cyfrę, a `n // base` ją usuwa. Składając liczbę od lewej, użyj `value = value * base + digit`. Przy rewersie pobierasz cyfry kolejno od prawej. |
| **Fibonacci** | Zacznij od `a, b = 0, 1` i aktualizuj parę przez `a, b = b, a + b`. Sprawdź numerację w treści. |
| **Ułamki, zbiory i krotki** | Ułamek zapisuj jako `(numerator, denominator)`. Przy dodatnich mianownikach porównujesz `a/b` i `c/d` przez `a*d` i `c*b`. Zbiór `set()` przechowuje różne wartości, a krotkę współrzędnych rozpakujesz przez `row, col = position`. |

## Dodatkowo · sumy prefiksowe

Zacznij od `prefix = [0]`. Dla każdej wartości dopisz `prefix[-1] + value`. Wtedy suma fragmentu `values[left:right]` wynosi `prefix[right] - prefix[left]`. Przygotowanie tablicy zajmuje `O(n)`, a obliczenie jednej sumy `O(1)). Wzór działa również dla liczb ujemnych.
