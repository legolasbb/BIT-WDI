# Zajęcia 3. Wprowadzenie do rekurencji

## Kolejność rozwiązywania zadań

1. [Zbuduj wzór](zbuduj-wzor/tresc.md)
2. [Liczby w pudełkach](liczby-w-pudelkach/tresc.md)
3. [Cyfra we wzorze](cyfra-we-wzorze/tresc.md)

## Wprowadzenie

Funkcja rekurencyjna wywołuje samą siebie. W poniższych przykładach każde takie wywołanie rozwiązuje mniejszy przypadek tego samego problemu. Porównując wersję z pętlą z wersją rekurencyjną, zastanów się, jak z wyników mniejszych przypadków można złożyć odpowiedź.

## Suma liczb od 1 do `n`

### Problem

Dla liczby całkowitej `n >= 0` obliczamy `1 + 2 + … + n`. Dla `n = 4` wynik wynosi `10`. Dla `n = 0` suma nie ma składników i wynosi `0`.

### Rozwiązanie iteracyjne

```python
def sum_to(n):
    total = 0
    for number in range(1, n + 1):
        total += number
    return total
```

Dla `n = 4` zmienna `total` przyjmuje kolejno wartości `0`, `1`, `3`, `6`, `10`. Kiedy wynosi `6`, zawiera już sumę liczb od `1` do `3`. Do końcowego wyniku brakuje tylko `4`.

### Rozwiązanie rekurencyjne

Skoro `sum_to(4) = 4 + sum_to(3)`, tę samą zależność możesz zapisać dla `3` i `2`. Dla jakiego argumentu wynik znasz od razu?

```python
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)
```

- **Przypadek bazowy.** Dla `n == 0` zwracamy gotowy wynik bez kolejnego wywołania.
- **Krok rekurencyjny.** Obliczamy tę samą sumę dla `n - 1` i do otrzymanego wyniku dodajemy `n`. Każdy krok przybliża argument do zera.

Dla `sum_to(3)` najpierw od lewej do prawej pojawiają się wywołania, a potem w odwrotnej kolejności wracają wyniki.

```text
Wywołania:  sum_to(3) → sum_to(2) → sum_to(1) → sum_to(0)
Wyniki:         6     ←     3     ←     1     ←     0
```

W chwili, gdy działa `sum_to(0)`, gdzie jest trójka, którą trzeba dodać? Wywołanie `sum_to(3)` nadal czeka i pamięta własne `n`. Gdy dostanie wynik `3` z `sum_to(2)`, wykona dodawanie i zwróci `6`. Aktywne wywołania tworzą **stos wywołań**.

### Krótki przykład z mnożeniem. Silnia

Silnia `n!` to iloczyn liczb od `1` do `n`. Na przykład `4! = 4 * 3! = 24`. Przypadkiem bazowym jest `0! = 1`.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

## Ciąg Fibonacciego

### Problem

Dla liczby całkowitej `n >= 0` obliczamy wyraz ciągu o indeksie `n`. Pierwsze dwie wartości to `F(0) = 0` i `F(1) = 1`. Każdy następny wyraz jest sumą dwóch poprzednich.

| Indeks `n` | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| `F(n)` | 0 | 1 | 1 | 2 | 3 | 5 |

### Rozwiązanie iteracyjne

```python
def fib(n):
    if n == 0:
        return 0

    previous, current = 0, 1
    for i in range(2, n + 1):
        next_value = previous + current
        previous = current
        current = next_value

    return current
```

Dla `fib(4)` startujemy od pary `(0, 1)`, a kolejne kroki dają `(1, 1)`, `(1, 2)` i `(2, 3)`. Ile poprzednich wartości potrzeba w każdym kroku?

### Rozwiązanie rekurencyjne

Jakie wyniki wystarczy znać, żeby obliczyć `fib(4)`? Tym razem potrzebujemy **dwóch** mniejszych wyników, `fib(3)` i `fib(2)`. Wartości dla `0` i `1` znamy od razu, więc mamy dwa przypadki bazowe.

```python
def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)
```

Rysunek pokazuje wywołania dla `fib(4)`. Każda kreska łączy wywołanie z jednym z tych, których wyniku potrzebuje. Spróbuj dopisać wyniki od dołu, zaczynając od przypadków bazowych.

```text
fib(4)
├── fib(3)
│   ├── fib(2)
│   │   ├── fib(1)
│   │   └── fib(0)
│   └── fib(1)
└── fib(2)
    ├── fib(1)
    └── fib(0)
```

`fib(2)` pojawia się na rysunku dwukrotnie. W pokazanej wersji rekurencyjnej każde z tych wywołań liczy ten sam wynik od początku. W wersji z pętlą przechowujemy obliczone wartości w zmiennych i wykorzystujemy je w kolejnych krokach.

## Podsumowanie

Uzupełnij trzy zdania dla obu przykładów.

1. Znam wynik od razu, gdy…
2. Większy problem sprowadzam do tego samego problemu dla…
3. Z wyników mniejszych problemów składam odpowiedź przez…

W `sum_to` bierzemy jeden mniejszy wynik i dodajemy `n`. W Fibonaccim bierzemy dwa mniejsze wyniki i je dodajemy. Przy projektowaniu rozwiązania rekurencyjnego szukamy mniejszych przypadków tego samego problemu, ustalamy, kiedy znamy odpowiedź od razu, i określamy, jak z tych odpowiedzi złożyć wynik.
