# Powtórka teorii przed kolokwium z WDI

## 1. Pętle

- `for value in values` przechodzi po wartościach. Użyj go, gdy interesuje Cię np. suma lub liczba elementów spełniających warunek.
- `for index in range(len(values))` przechodzi po indeksach. Przydaje się, gdy porównujesz sąsiadów, zmieniasz elementy listy albo potrzebujesz granic fragmentu. Jeśli potrzebujesz i indeksu, i wartości, użyj `for index, value in enumerate(values)`.
- `range(start, stop, step)` zaczyna od `start` i kończy przed `stop`. Domyślny krok to 1. `range(2, 5)` daje 2, 3, 4, a `range(4, 1, -1)` daje 4, 3, 2.
- `while condition` sprawdza warunek przed każdym krokiem. Zapisz, jaka zmiana w środku pętli przybliża ją do końca. Przykładowo przy odczytywaniu cyfr `number //= 10` zmniejsza każdą dodatnią liczbę.
- `continue` przechodzi do następnej iteracji, `break` kończy najbliższą pętlę, a `return` kończy całą funkcję. Przy sprawdzaniu wielu prób `break` w wewnętrznej pętli pozwala przerwać bieżącą próbę.

### Co zapamiętywać w pętli

Przed kodowaniem nazwij stan po każdej iteracji. `total` może oznaczać sumę aktualnego fragmentu, `length` jego długość, a `best` najlepszy wynik ze wszystkich dotychczasowych prób. Na początku kolejnej próby od nowa ustaw stan tej próby i zachowaj `best`. Przy szukaniu maksimum zainicjalizuj je pierwszym poprawnym kandydatem, jeśli odpowiedź może być ujemna. Aktualizacja przy `score > best` zachowa pierwszy wynik w razie remisu.

Przy warunku „istnieje” możesz zwrócić `True` po pierwszym trafieniu. Przy warunku „każdy” możesz zwrócić `False` po pierwszym kontrprzykładzie. Gdy np. szukasz wiersza, w którym **każda** liczba ma nieparzystą cyfrę, sprawdzaj osobno warunek dla pojedynczej liczby, całego wiersza i planszy.

## 2. Listy jednowymiarowe

### Tworzenie, indeksowanie i slicing

W zadaniach WDI tablicę jednowymiarową zwykle zapisujemy jako listę Pythona. `[]` daje pustą listę, `[0] * n` daje listę `n` zer, a `append` dopisuje element na końcu. Dla niepustej listy zwykłe indeksy biegną od `0` do `len(values) - 1`. Python pozwala też używać indeksów ujemnych. `values[-1]` oznacza ostatni element, dlatego jawnie sprawdzaj dolną granicę, jeśli indeks wyliczasz z przesunięcia.

```python
values = [4, 2, 7, 3]
values[1] = 5
middle = values[1:3]    # [5, 7]
first_two = values[:2]  # [4, 5]
tail = values[2:]       # [7, 3]
reverse = values[::-1]  # [3, 7, 5, 4]
```

W `values[start:stop:step]` koniec jest wyłączony. Slicing listy tworzy nową listę i kopiuje tyle pozycji, ile ma wynik. Samo odczytanie jednego elementu przez indeks ma stały koszt. Jeśli w pętli po wartościach przypiszesz `value = 0`, zmienisz tylko zmienną pętli. Aby zmienić listę, przypisz `values[index] = 0`.

### Sąsiedzi i spójne fragmenty

Jeśli porównujesz pary `values[index]` i `values[index + 1]`, ostatni początkowy indeks to `len(values) - 2`. Jeżeli sąsiedzi mogą być o dwie pozycje dalej, przytnij zakres do granic listy. Gdy lista naprawdę opisuje cykl, `(index + 1) % len(values)` przechodzi z ostatniej pozycji na pierwszą. Do pełnego obchodu po niepustej liście wystarczy wykonać dokładnie tyle kroków, ile ma elementów.

**Spójny fragment** obejmuje wszystkie indeksy między początkiem i końcem. W `[8, 3, 5, 2]` fragment `[3, 5]` jest spójny. Wybranie tylko 8 i 5 pomija element między nimi. Gdy zadanie mówi o fragmencie, ustal też, czy wolno wybrać całą listę i jaka jest minimalna długość.

Do znalezienia najdłuższego rosnącego fragmentu wystarczy jedno przejście. Gdy bieżący element jest większy od poprzedniego, wydłużamy fragment. W przeciwnym razie bieżący element zaczyna nowy. Aktualizacja wyniku w każdym kroku uwzględnia fragment kończący się na ostatnim elemencie.

```python
def longest_increasing_run(values):
    if not values:
        return 0

    length = best = 1
    for index in range(1, len(values)):
        if values[index - 1] < values[index]:
            length += 1
        else:
            length = 1
        best = max(best, length)
    return best
```

W analogicznym zadaniu o fragmencie arytmetycznym porównujesz różnice kolejnych par. Gdy różnica się zmienia, ostatnia para może już być początkiem następnego fragmentu. Przy wybieraniu dwóch różnych pozycji bez znaczenia kolejności rozważaj pary z `left < right`, żeby każdą sprawdzić raz.

### Dwa wskaźniki i przesuwane okno

Gdy nie widać od razu szybkiego rozwiązania, zacznij od wyznaczenia dopuszczalnych początków i końców fragmentu. Przy ustalonym początku, przesuwając koniec o jeden element, możesz dodać nową wartość do bieżącej sumy. W ten sposób sprawdzisz wszystkie fragmenty w `O(n²)` czasu.

**Przesuwane okno** pojawiło się w *Ostatnim transporcie*. Prawy indeks dopisuje kolejną dodatnią masę. Jeśli suma przekracza limit, przesuwamy lewy indeks w prawo i odejmujemy usuwane masy, aż okno znów się zmieści.

```python
def best_load(weights, limit):
    left = total = best = 0
    for right, weight in enumerate(weights):
        total += weight
        while left <= right and total > limit:
            total -= weights[left]
            left += 1
        best = max(best, total)
    return best
```

Dla `[4, 2, 1, 5]` i limitu 6 po dodaniu 1 mamy sumę 7, więc usuwamy z lewej 4. Po dodaniu 5 mamy sumę 8, więc usuwamy 2 i otrzymujemy fragment `[1, 5]` o sumie 6. Każdy indeks przesuwa się najwyżej `n` razy, łącznie mamy więc `O(n)` kroków. Przy liczbach ujemnych rozszerzenie okna może zmniejszyć sumę, więc takie przesuwanie granic mogłoby pominąć poprawny fragment.

W *Równych bilansach* dwa wskaźniki wyznaczają zewnętrzne końce **dwóch** fragmentów, po obu stronach ustalonej przerwy. Przy nierównych sumach rozszerzamy fragment o mniejszej sumie. Rozszerzenie większego tylko pogłębiłoby różnicę, bo wszystkie wartości są dodatnie. W obu zadaniach kluczowe pytanie brzmi **jakie możliwości pomijam po przesunięciu wskaźnika i dlaczego mogę je pominąć?**

### Sumy prefiksowe

Jeśli wielokrotnie potrzebujesz sumy fragmentu, przygotuj listę `prefix`, w której `prefix[count]` to suma pierwszych `count` elementów. Zacznij od `prefix[0] == 0`. Suma elementów od `left` włącznie do `right` wyłącznie wynosi `prefix[right] - prefix[left]`.

```python
values = [4, -2, 7, 3]
prefix = [0]
for value in values:
    prefix.append(prefix[-1] + value)

fragment_sum = prefix[4] - prefix[1]  # -2 + 7 + 3 = 8
```

Przygotowanie prefiksów zajmuje `O(n)` czasu i pamięci. Potem każdą sumę obliczamy w `O(1)`. Wzór działa również dla liczb ujemnych. Jeśli nadal sprawdzasz wszystkie pary granic, całość zajmie `O(n²)`.

## 3. Tablice dwu- i wielowymiarowe

### Tworzenie i przechodzenie

Tablica dwuwymiarowa to lista wierszy. Utwórz każdy wiersz osobno. Dla niepustej prostokątnej tablicy liczba wierszy to `len(board)`, a liczba kolumn to `len(board[0])`. Do odczytu pola służy `board[row][col]`.

```python
rows, cols = 2, 3
board = [[0] * cols for _ in range(rows)]
board[1][2] = 7

for row in range(rows):
    for col in range(cols):
        value = board[row][col]
```

W ustalonym wierszu zmieniasz tylko `col`, a w ustalonej kolumnie tylko `row`. Dla kwadratowej planszy o boku `n` przekątne mają pola `board[index][index]` i `board[index][n - 1 - index]`. Blok prostokątny otrzymasz przez wybranie zakresu wierszy i wycięcie zakresu kolumn w każdym z nich. Samo `board[first:last]` wybiera wyłącznie wiersze.

Sąsiada wyznaczasz przez dodanie przesunięcia do wiersza i kolumny. Następnie sprawdzasz `0 <= row < rows` oraz `0 <= col < cols`. Ustal z treści, czy sąsiad musi stykać się bokiem, czy może leżeć po skosie. Przy większej liczbie wymiarów zasada jest ta sama. Przykładowo `grid[layer][row][col]` najpierw wybiera warstwę, potem wiersz i kolumnę.

### Przypisanie, kopia płytka i kopia głęboka

```python
from copy import copy, deepcopy

board = [[1, 2], [3, 4]]
alias = board
shallow = copy(board)       # tu to samo co board.copy() albo board[:]
copied_rows = [row[:] for row in board]
deep = deepcopy(board)

shallow[0][0] = 9
# Zmianę widać też w board i alias.
# copied_rows i deep nadal mają 1 w polu [0][0].
```

Przypisanie `alias = board` daje drugą nazwę dla tej samej listy. Kopia płytka ma osobną listę zewnętrzną i współdzieli obiekty znajdujące się w środku. Dla tablicy liczb wystarczy skopiować każdy wiersz osobno. Jeśli wewnątrz wierszy znajdują się kolejne zmienialne struktury, `deepcopy` kopiuje również te poziomy. Konstrukcja `[[0] * cols] * rows` od początku współdzieli jeden wiersz między wszystkimi pozycjami.

### Rozpoznawanie schematu na planszy

- **Agregacja.** Gdy kilka prób korzysta z tych samych sum wierszy lub kolumn, policz każdą sumę raz. Sprawdź, czy pola na przecięciach trzeba policzyć tylko raz.
- **Skanowanie linii.** W *Mostach między wyspami* przechodzisz po wierszu lub kolumnie, pamiętając ostatnią wyspę i koszt odcinka oceanu od tego pola.
- **Zmiana na próbę.** W zadaniu o naprawianiu planszy wybierasz np. parę pól, zamieniasz ich zawartość, sprawdzasz warunek i w razie potrzeby cofasz zamianę przed następną próbą.

## 4. Rekurencja

Najpierw opisz **znaczenie jednego wywołania**. Na przykład `sum_boxes(box)` zwraca sumę liczb znajdujących się w danym pudełku, również tych schowanych w środku innych pudełek. Potem odpowiedz na trzy pytania.

1. **Kiedy znam wynik od razu?** Puste pudełko daje 0. Przy szukaniu trasy przypadkiem bazowym może być dojście do celu albo wyczerpanie limitu ruchów.
2. **Jaki jest mniejszy przypadek?** W pudełkach to zawartość wewnętrznego pudełka. W *Cyfrze we wzorze* schodzisz o poziom wzoru niżej i przeliczasz indeks względem wybranej połowy. Przy wyborze elementów przechodzisz do kolejnego indeksu i masz o jeden wybór mniej do rozpatrzenia.
3. **Jak użyję odpowiedzi?** Sumę podpojemnika dodajesz do wyniku. Przy kilku możliwych ruchach możesz potrzebować odpowiedzi logicznej, sumy liczby rozwiązań albo minimum z kosztów zwróconych przez gałęzie.

### Jedna decyzja, kilka możliwości

W zadaniu z odważnikami każdy odważnik możesz wziąć lub pominąć. Stan podproblemu to indeks następnego odważnika oraz pozostała masa. Przyjmujemy dodatnie masy odważników i nieujemną masę docelową.

```python
def can_weigh(weights, target):
    def search(index, remaining):
        if remaining == 0:
            return True
        if remaining < 0 or index == len(weights):
            return False

        return (
            search(index + 1, remaining - weights[index])
            or search(index + 1, remaining)
        )

    return search(0, target)
```

Przy `or` po pierwszym sukcesie nie sprawdzamy drugiej gałęzi. To wystarcza do odpowiedzi „czy istnieje?”. Gdy zadanie pyta o **najkrótszą** drogę, pierwszy znaleziony powrót w przeszukiwaniu rekurencyjnym może być dłuższy od kolejnego. Przy małym limicie ruchów można przejrzeć dopuszczalne gałęzie z tym limitem i wybrać najmniejszą długość.

Każde aktywne wywołanie ma własne zmienne lokalne. Jeśli przekazujesz w dół tę samą listę i zmieniasz ją w miejscu, kolejne gałęzie zobaczą tę zmianę. Przy budowaniu rozwiązania na wspólnej liście stosuj parę `append` i `pop`, żeby przed następną gałęzią przywrócić poprzedni stan. Narysowanie dwóch lub trzech poziomów drzewa wywołań pomaga zauważyć pominięty przypadek bazowy albo wielokrotne liczenie tego samego podproblemu.

## 5. Narzędzia do zadań kolokwialnych

### Pierwszość, dzielniki i rozkład na czynniki

Liczba pierwsza jest większa od 1 i ma dokładnie dwa dodatnie dzielniki. Jeśli liczba złożona rozkłada się na iloczyn dwóch liczb większych od 1, co najmniej jedna z nich jest nie większa od pierwiastka. Warunek `divisor * divisor <= number` pozwala sprawdzić tę granicę za pomocą liczb całkowitych.

```python
def is_prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def prime_factors(number):
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1

    if number > 1:
        factors.append(number)
    return factors
```

Rozkład obliczamy dla dodatnich liczb całkowitych. `prime_factors(72)` daje `[2, 2, 2, 3, 3]`. Jeśli liczą się tylko różne czynniki, użyj `set(prime_factors(number))`. W zadaniu o skokach dzielnik ma być dodatkowo **mniejszy od danej liczby**, więc liczba pierwsza nie daje dozwolonej długości skoku.

Przy wypisywaniu wszystkich dzielników, gdy `divisor` dzieli `number`, drugi dzielnik z pary to `number // divisor`. Dla kwadratu środkowy dzielnik liczymy raz. Jeśli potrzebujesz dzielników właściwych, pomiń samą liczbę. Do znalezienia następnej liczby pierwszej zacznij od `number + 1` i sprawdzaj kolejne wartości.

### NWD i dokładne ułamki

Algorytm Euklidesa zastępuje parę `a, b` parą `b, a % b`, aż drugi argument stanie się zerem. Dla liczb dodatnich `gcd(a, b) == 1` oznacza, że są względnie pierwsze.

```python
def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
```

Ułamek możesz trzymać jako krotkę `(numerator, denominator)`. Przy dodatnich mianownikach porównujesz `a / b` i `c / d`, porównując całkowite iloczyny `a * d` i `c * b`. Suma ma licznik `a * d + c * b` i mianownik `b * d`. Możesz skrócić obie liczby przez ich NWD. To przydatne, gdy treść wymaga dokładnej równości sum.

### Cyfry, podstawy i Fibonacci

Dla liczby nieujemnej i podstawy `base >= 2` wyrażenie `number % base` daje ostatnią cyfrę w podstawie `base`, a `number // base` usuwa tę cyfrę. Przy odczytywaniu cyfr od lewej do prawej aktualizujesz wartość przez `value = value * base + digit`.

```python
def to_digits(number, base):
    if number == 0:
        return [0]

    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


def from_digits(digits, base):
    value = 0
    for digit in digits:
        value = value * base + digit
    return value
```

W zapisie dziesiętnym końcówka o długości `k` to `number % 10**k`. Usunięcie tej końcówki to `number // 10**k`. Odwróconą liczbę można budować, zdejmując ostatnie cyfry po jednej i dopisując je do wyniku przez `reverse = reverse * 10 + digit`. Końcowe zera liczby wejściowej stają się wiodącymi zerami i znikają w wyniku liczbowym.

W ciągu Fibonacciego wystarczy pamiętać dwa ostatnie stany. Z pary `a, b = 0, 1` przechodzisz do `a, b = b, a + b`. Tak możesz generować kolejne wyrazy lub znaleźć pierwszy wyraz większy od zadanego progu. Sprawdź w treści, od jakich wartości i jakiego indeksu zaczyna się ciąg.

### Zbiory i krotki

Zbiór przechowuje różne wartości, dlatego pasuje do porównywania zbiorów cyfr lub czynników pierwszych. Pusty zbiór utworzysz przez `set()`. Operator `in` sprawdza przynależność, a `==` porównuje zawartość dwóch zbiorów. W zadaniach o liczbie wystąpień użyj licznika, bo zbiór nie przechowuje powtórzeń.

Krotka jest wygodna do zapisu współrzędnych, dozwolonego ruchu lub licznika i mianownika ułamka. Zapis `row, col = position` rozpakowuje dwa elementy krotki do osobnych zmiennych.

## Przed oddaniem rozwiązania

1. Ustal, co funkcja ma **zwracać**, co ma zrobić przy braku rozwiązania i czy może zmieniać dane wejściowe.
2. Prześledź mały przykład i przypadek brzegowy. Dobierz przypadek do zadania, np. remis, skrajny indeks, fragment kończący się na ostatnim elemencie albo powrót w dokładnie tylu ruchach, ile wynosi limit.
3. Policz, ile prób wykonujesz i co kosztuje jedna próba. Zwróć uwagę na ponowne sumowanie, kopiowanie tablic w pętli i liczbę gałęzi rekurencji.
