# Zadanie 4. Zamienione cyfry

## 1. Co trzeba zrobić?

Szukamy największej wielokrotności `dzielnik`, którą da się otrzymać z liczby
`numer` przez dokładnie jedną zamianę dwóch sąsiednich, różnych cyfr.
Nie wolno zamieniać liczby na napis ani na listę cyfr. Po zamianie pierwsza
cyfra nie może być zerem. Jeśli żadna zamiana nie spełnia warunków, zwracamy
`0`.

Nie wystarczy sprawdzić, czy sam `numer` jest podzielny przez `dzielnik`.
Trzeba faktycznie zamienić dwie różne cyfry.

## 2. Rozwiązanie proste (brute force)

### Pomysł

Jeśli numer ma $d$ cyfr, istnieje $d-1$ par sąsiadujących pozycji. Możemy
sprawdzić każdą możliwą parę:

1. Policzyć cyfry i wyznaczyć najmniejszą liczbę o tej samej liczbie
   cyfr (np. dla czterech cyfr jest to `1000`).
2. Dla każdej pary odczytać numer od prawej do lewej za pomocą `%` i `//`,
   odtwarzając go w zmiennej `kandydat`.
3. Na dwóch wybranych pozycjach wstawić cyfry w odwrotnej kolejności.
4. Odrzucić niepoprawne wyniki i zapamiętać największą znalezioną
   wielokrotność dzielnika.

Pozycje liczymy od prawej strony, zaczynając od zera. Zmienna `p` przechowuje
wagę aktualnej pozycji: kolejno `1`, `10`, `100` itd. Dzięki temu możemy
odtwarzać liczbę przez dodawanie `cyfra * p`.

### Kod

```python
def zamienione_cyfry(numer: int, dzielnik: int) -> int:
    d = 1
    prog = 1
    pozostale = numer
    while pozostale >= 10:
        pozostale //= 10
        d += 1
        prog *= 10

    wynik = 0
    for i in range(d - 1):
        pozostale = numer
        kandydat = 0
        p = 1
        j = 0

        while j < d:
            if j == i:
                a = pozostale % 10
                b = (pozostale // 10) % 10
                # Zamieniamy jednocześnie cyfry z pozycji j i j + 1.
                kandydat += b * p + a * (10 * p)
                pozostale //= 100
                p *= 100
                j += 2
            else:
                cyfra = pozostale % 10
                kandydat += cyfra * p
                pozostale //= 10
                p *= 10
                j += 1

        # Ten sam numer oznacza zamianę równych cyfr.
        # Numer mniejszy od progu oznacza zero na początku.
        if kandydat != numer and kandydat >= prog:
            if kandydat % dzielnik == 0:
                wynik = max(wynik, kandydat)

    return wynik
```

### Dlaczego to działa?

Pętla zewnętrzna rozpatruje każdą parę sąsiednich pozycji dokładnie raz.
Pętla wewnętrzna odtwarza wszystkie cyfry na ich oryginalnych pozycjach
z wyjątkiem wybranej pary, w której odwraca kolejność cyfr.

Próg `prog` gwarantuje zachowanie liczby cyfr. Porównanie z oryginalnym
numerem odrzuca zamiany równych cyfr, a modulo sprawdza podzielność.
Spośród wszystkich poprawnych kandydatów wybieramy największego.

### Złożoność

- Czasowa: **$O(d^2)$** – dla każdej z $d-1$ par odtwarzamy wszystkie $d$ cyfr.
- Pamięciowa: **$O(1)$** dodatkowych zmiennych liczbowych.

## 3. Rozwiązanie szybsze – zmieniamy tylko dwie cyfry

### Pomysł

Nie ma potrzeby za każdym razem odtwarzać całego numeru. Wszystkie cyfry
poza zamienianą parą pozostają bez zmian.

Niech `a` będzie prawą cyfrą rozpatrywanej pary, `b` lewą, a `p`
wagą pozycji prawej cyfry. Na przykład w liczbie `1234` dla pary
`23` mamy `a = 3`, `b = 2`, `p = 10`.

Przed zamianą wkład tych cyfr do liczby wynosi:

$$
b\cdot 10p + a\cdot p
$$

Po zamianie wynosi:

$$
a\cdot 10p + b\cdot p
$$

Różnica pomiędzy nową i starą liczbą to zatem:

$$
(a\cdot 10p + b\cdot p) -
(b\cdot 10p + a\cdot p)
=9(a-b)p.
$$

Nowy numer otrzymamy bez odczytywania pozostałych cyfr:

$$
\text{kandydat}=\text{numer}+9(a-b)p.
$$

Przechodzimy przez pary od prawej do lewej w jednej pętli:

- `pozostale` to kopia numeru, z której odrzuciliśmy już cyfry na prawo od aktualnej pary;
- `p` to wartość pozycji prawej cyfry tej pary;
- `wynik` to największy dotychczas znaleziony poprawny numer.

Warunek `pozostale < 100` oznacza, że rozpatrujemy dwie najbardziej
znaczące cyfry (w pętli `pozostale` ma zawsze co najmniej dwie cyfry).
Jeśli prawa cyfra tej pary jest zerem, zamiana dałaby zero na początku.

### Kod

```python
def zamienione_cyfry(numer: int, dzielnik: int) -> int:
    wynik = 0
    pozostale = numer
    p = 1

    while pozostale >= 10:
        a = pozostale % 10
        b = (pozostale // 10) % 10

        if a != b and not (pozostale < 100 and a == 0):
            kandydat = numer + 9 * (a - b) * p

            if kandydat % dzielnik == 0:
                wynik = max(wynik, kandydat)

        pozostale //= 10
        p *= 10

    return wynik
```

### Przykład krok po kroku

Szukamy wyniku `zamienione_cyfry(5541, 3)`.

| `pozostale` | `p` | Lewa cyfra `b` | Prawa cyfra `a` | Kandydat | Wynik po kroku |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5541 | 1 | 4 | 1 | 5541 − 27 = 5514 | 5514 |
| 554 | 10 | 5 | 4 | 5541 − 90 = 5451 | 5514 |
| 55 | 100 | 5 | 5 | Pomijamy (równe cyfry) | 5514 |

Oba utworzone numery są podzielne przez 3, ale `5514` jest większy.

Zwróć uwagę, że kandydat za każdym razem powstaje na podstawie
oryginalnego numeru `5541`, a nie wyniku poprzedniej zamiany.
Inaczej moglibyśmy wykonać więcej niż jedną zamianę.

### Dlaczego to działa?

Na początku każdej iteracji ostatnie dwie cyfry zmiennej `pozostale`
są kolejną parą sąsiednich cyfr oryginalnego numeru, a `p` jest
wagą prawej pozycji tej pary. Dzielenie przez 10 i mnożenie `p`
przez 10 przesuwają rozpatrywaną parę o jedną pozycję w lewo.

Wyprowadzony wzór zmienia dokładnie te dwie cyfry. Sprawdzamy każdą
dopuszczalną parę, odrzucając równe cyfry, zero na początku i liczby
niepodzielne przez dzielnik. Po zakończeniu pętli nie ma już żadnej
pary do sprawdzenia, więc `wynik` zawiera największego poprawnego
kandydata lub `0`, jeśli żaden nie istniał.

### Złożoność

- Czasowa: **$O(d)$** – każda z $d-1$ par jest rozpatrywana w jednej
  iteracji, bez dodatkowej pętli.
- Pamięciowa: **$O(1)$** dodatkowych zmiennych liczbowych.

## 4. Przypadki brzegowe

| Wywołanie | Wynik | Dlaczego? |
| --- | ---: | --- |
| `zamienione_cyfry(7, 7)` | 0 | Jedna cyfra nie tworzy pary. |
| `zamienione_cyfry(222, 2)` | 0 | Nie ma dwóch sąsiednich różnych cyfr. |
| `zamienione_cyfry(100, 1)` | 0 | Zamiana zer jest niedozwolona, a zamiana pierwszych dwóch cyfr dałaby zero na początku. |
| `zamienione_cyfry(101, 11)` | 110 | Zero wewnątrz liczby można przesuwać. |
| `zamienione_cyfry(1203, 10)` | 1230 | Przesunięcie zera na koniec daje poprawną wielokrotność 10. |
| `zamienione_cyfry(21, 7)` | 0 | Oryginał jest podzielny przez 7, ale liczba po zamianie (12) nie jest. |

## 5. Porównanie rozwiązań

| Rozwiązanie | Liczba operacji arytmetycznych | Dodatkowa pamięć (liczba zmiennych) |
| --- | --- | --- |
| Odtwarzanie numeru dla każdej pary | $O(d^2)$ | $O(1)$ |
| Obliczanie różnicy | $O(d)$ | $O(1)$ |

Analiza przyjmuje uproszczony model, w którym pojedyncza operacja
arytmetyczna na liczbie całkowitej ma stały koszt. W Pythonie liczby
całkowite mogą mieć dowolnie wiele cyfr, więc rzeczywisty koszt tych
operacji i pamięć zajmowana przez pojedyncze liczby rosną wraz z ich
rozmiarem. Obie implementacje używają wyłącznie arytmetyki całkowitej,
dzięki czemu unikają utraty precyzji, która mogłaby wystąpić przy
wykorzystaniu liczb zmiennoprzecinkowych.

## 6. Sprawdzenie rozwiązania

Aby sprawdzić wybraną wersję, wklej funkcję do pliku
`zaj1/zamienione-cyfry/zamienione_cyfry.py` i uruchom z głównego
katalogu repozytorium:

```bash
python -m pytest zaj1/zamienione-cyfry
```
