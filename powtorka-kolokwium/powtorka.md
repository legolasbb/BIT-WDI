# Powtórka przed kolokwium z WDI

## Pętle i listy jednowymiarowe

Wybierz sposób iteracji według tego, czego potrzebujesz w środku pętli. `range(start, stop, step)` nie obejmuje `stop`, nawet przy kroku ujemnym. Przed odczytem sąsiada sprawdź obie granice indeksu, bo `-1` oznacza ostatni element.

```python
values = [4, 2, 7, 3]

for value in values:
    print(value)                       # Same wartości.

for index in range(len(values) - 1):
    print(values[index], values[index + 1])  # Sąsiednie pary.

for index, value in enumerate(values):
    print(index, value)                # Indeks i wartość.

middle = values[1:3]                    # [2, 7]
reverse = values[::-1]                  # [3, 7, 2, 4]
```

`[]` daje pustą listę, `[0] * n` daje `n` zer, a `append` dopisuje element. Zmiana elementu wymaga przypisania przez indeks, np. `values[1] = 0`. Slicing `values[left:right]` tworzy płytką kopię fragmentu bez pozycji `right`. W cyklicznej liście o dodatniej długości `(index + 1) % len(values)` zawija indeks do początku.

### Stan pętli i dwa wskaźniki

Zapamiętuj bieżącą sumę lub długość osobno od najlepszego wyniku. W zadaniu o najdłuższym rosnącym fragmencie po przerwaniu wzrostu ustaw bieżącą długość na 1, bo aktualny element zaczyna kolejny fragment. Jeśli najlepszy wynik może być ujemny, zacznij od pierwszego poprawnego kandydata. Aktualizacja przy `score > best` zachowuje wcześniejszy wynik w razie remisu.

Przykład przesuwanego okna z *Ostatniego transportu*. Masy są dodatnie, a limit jest nieujemny.

```python
def best_load(weights, limit):
    left = 0
    total = 0
    best = 0

    for right in range(len(weights)):
        total += weights[right]
        while total > limit:
            total -= weights[left]
            left += 1

        best = max(best, total)

    return best
```

`while` sprawdza warunek przed każdym krokiem. Tutaj każdy krok usuwa jedną masę i przesuwa lewą granicę. Obie granice idą wyłącznie w prawo, więc łącznie wykonujemy `O(n)` kroków. W *Równych bilansach* rozszerzamy fragment o mniejszej sumie. Oba przykłady korzystają z tego, jak suma zmienia się przy dodawaniu dodatnich liczb.

`continue` przechodzi do następnej iteracji, `break` kończy najbliższą pętlę, a `return` kończy całą funkcję. Przy kilku próbach `break` w pętli wewnętrznej pozwala przerwać bieżącą próbę.

## Tablice dwu- i wielowymiarowe

```python
from copy import copy, deepcopy

rows, cols = 2, 3
board = [[0] * cols for _ in range(rows)]
board[1][2] = 7

for row in range(len(board)):
    for col in range(len(board[row])):
        print(row, col, board[row][col])

alias = board
shallow = copy(board)
copied_rows = [row[:] for row in board]
deep = deepcopy(board)
```

- **Indeksy.** `board[row][col]` wybiera pole. Przy stałej kolumnie zmieniasz wiersz. Na przekątnych kwadratowej tablicy o boku `n` indeksy to `(i, i)` i `(i, n - 1 - i)`. Blok prostokątny wycinasz przez slicing wierszy, a następnie kolumn w każdym wybranym wierszu. Kolejne wymiary dodają indeksy, np. `grid[layer][row][col]`.
- **Kopie.** `alias` wskazuje tę samą tablicę. `copy(board)`, `board.copy()` i `board[:]` tworzą osobną listę zewnętrzną i współdzielą wiersze. Dla tablicy liczb wystarczy skopiować każdy wiersz. `deepcopy` kopiuje także głębiej zagnieżdżone listy. Zapis `[[0] * cols] * rows` tworzy kilka odwołań do jednego wiersza.
- **Schematy.** Skanuj całe wiersze i kolumny, jak w *Mostach między wyspami*. Sumy używane w wielu próbach policz raz, jak w *Dwóch wieżach*. Po zmianie planszy na próbę przywróć jej stan przed kolejną próbą.

## Rekurencja

1. **Stan.** Co oznacza wynik jednego wywołania? W przykładzie `search(index, remaining)` odpowiada, czy odważnikami od indeksu `index` da się odważyć pozostałą masę.
2. **Przypadek bazowy.** Dla pozostałej masy 0 mamy sukces. Ujemna masa lub brak dalszych odważników oznacza porażkę.
3. **Mniejszy problem.** Każda decyzja zużywa jeden odważnik. Przechodzimy do `index + 1` i zmieniamy pozostałą masę tylko w gałęzi, która bierze odważnik.
4. **Złożenie wyniku.** `or` wystarcza do pytania o istnienie rozwiązania. Do znalezienia najkrótszej drogi porównaj długości dopuszczalnych dróg. Jeśli gałęzie współdzielą listę i dopisujesz element przez `append`, po powrocie przywróć stan przez `pop`.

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

W *Liczbach w pudełkach* mniejszym problemem jest suma wewnętrznego pudełka. W *Cyfrze we wzorze* schodzisz o poziom wzoru niżej i przeliczasz indeks względem wybranej części.

## Narzędzia kolokwialne

### Pierwszość, dzielniki i rozkład na czynniki

Dzielniki występują w parach `divisor` i `number // divisor`, więc wystarczy szukać do pierwiastka włącznie. W rozkładzie usuwaj wszystkie wystąpienia znalezionego czynnika. Pozostałą liczbę większą od 1 dopisz na końcu. Funkcje rozkładu i dzielników poniżej przyjmują dodatnie liczby całkowite.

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


def next_prime(number):
    candidate = max(2, number + 1)
    while not is_prime(candidate):
        candidate += 1
    return candidate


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


def proper_divisors(number):
    if number == 1:
        return []

    divisors = [1]
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            other = number // divisor
            divisors.append(divisor)
            if other != divisor:
                divisors.append(other)
        divisor += 1

    return divisors
```

`prime_factors(72)` daje `[2, 2, 2, 3, 3]`, a `set(prime_factors(72))` daje `{2, 3}`. Jeśli skok ma być **właściwym** dzielnikiem pierwszym, wybierz ze zbioru tylko wartości mniejsze od liczby na polu. Lista dzielników właściwych pomija samą liczbę, zawiera pierwiastek z kwadratu tylko raz i może być nieposortowana.

### NWD i dokładne ułamki

NWD równy 1 oznacza względną pierwszość. Dla ułamków zapisanych jako krotki z dodatnimi mianownikami porównuj iloczyny na krzyż. Wynik porównania to `-1`, `0` lub `1`, zależnie od kolejności ułamków. Przy dodawaniu możesz od razu skrócić otrzymany ułamek.

```python
def gcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def compare_fractions(first, second):
    a, b = first
    c, d = second
    left = a * d
    right = c * b
    if left < right:
        return -1
    if left > right:
        return 1
    return 0


def add_fractions(first, second):
    a, b = first
    c, d = second
    numerator = a * d + c * b
    denominator = b * d
    divisor = gcd(numerator, denominator)
    return numerator // divisor, denominator // divisor
```

### Cyfry i systemy liczbowe

Dla liczby nieujemnej `number % base` daje ostatnią cyfrę, a `number // base` ją usuwa. `base` musi być co najmniej 2. Funkcja `from_digits` przyjmuje cyfry w kolejności od lewej i zakłada, że każda należy do zakresu od zera do `base - 1`.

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
    number = 0
    for digit in digits:
        number = number * base + digit
    return number


def reverse_decimal(number):
    reverse = 0
    while number > 0:
        reverse = reverse * 10 + number % 10
        number //= 10
    return reverse
```

W zapisie dziesiętnym `number % 10**k` bierze ostatnie `k` cyfr jako liczbę, a `number // 10**k` je odcina. Przy rewersie `1200` daje `21`. Jeśli interesuje Cię zbiór cyfr w danej podstawie, użyj `set(to_digits(number, base))`.

### Ciąg Fibonacciego

Każdy krok aktualizuje tylko dwa kolejne wyrazy. Poniżej przyjmujemy `F(0) = 0` i `F(1) = 1`. Sprawdź numerację i początkowe wyrazy w treści zadania.

```python
def first_fibonacci_above(limit):
    current, following = 0, 1
    while current <= limit:
        current, following = following, current + following
    return current
```

## Dodatkowo · sumy prefiksowe

`prefix[count]` przechowuje sumę pierwszych `count` elementów. Suma fragmentu `values[left:right]` to różnica dwóch takich sum. Przygotowanie prefiksów zajmuje `O(n)`, a pojedyncze zapytanie `O(1)`. Wzór działa też dla liczb ujemnych.

```python
def prefix_sums(values):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


values = [4, -2, 7, 3]
prefix = prefix_sums(values)
fragment_sum = prefix[4] - prefix[1]  # 8
```
