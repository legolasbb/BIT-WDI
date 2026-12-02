# Zadanie 2. Obchód stacji — opracowanie

## 1. Co trzeba zauważyć?

Technik zaczyna na dowolnej stacji z pustym wózkiem. Po każdym zleceniu jego ładunek musi należeć do przedziału od `0` do `pojemnosc` włącznie. Gdy to nie jest możliwe, kończy obchód **przed zaliczeniem** danej stacji. Nie może ominąć problematycznej stacji ani przejechać więcej niż jednego okrążenia.

Wynik to krotka `(indeks_startowy, liczba_obsluzonych_stacji)`; przy remisie wybieramy najmniejszy indeks. Jeśli żadna stacja nie może zostać obsłużona, wynikiem jest `(-1, 0)`.

Najważniejsze pytania przed napisaniem kodu:

- Jak przejść z ostatniego indeksu na pierwszy? Za pomocą `% n`, gdzie `n` to długość listy.
- Co trzeba pamiętać podczas pojedynczej próby? Bieżący ładunek i liczbę obsłużonych stacji.
- Kiedy przerwać próbę? Kiedy kolejne zlecenie narusza ograniczenie ładunku lub kiedy odwiedziliśmy już wszystkie stacje.
- Co trzeba pamiętać między próbami? Najlepszą znalezioną liczbę obsłużonych stacji oraz odpowiadający jej indeks.

## 2. Rozwiązanie proste — sprawdzenie wszystkich startów (brute force)

Dla każdego indeksu startowego przeprowadzamy niezależną symulację obchodu. Ładunek ustawiamy na `0`, po czym próbujemy obsłużyć najwyżej `n` kolejnych stacji. W próbie rozpoczynającej się od `start` stacja w kroku `k` ma indeks `(start + k) % n`.

```python
def obchod_stacji(zlecenia, pojemnosc):
    n = len(zlecenia)
    najlepszy_start = -1
    najwiecej = 0

    for start in range(n):
        ladunek = 0
        obsluzone = 0

        for k in range(n):
            stacja = (start + k) % n
            ladunek += zlecenia[stacja]

            if not 0 <= ladunek <= pojemnosc:
                break

            obsluzone += 1

        if obsluzone > najwiecej:
            najlepszy_start = start
            najwiecej = obsluzone

        # Nie da się obsłużyć więcej niż n stacji.
        if najwiecej == n:
            break

    return najlepszy_start, najwiecej
```

### Przykład

Dla `zlecenia = [-2, -1, 2, 2]` i `pojemnosc = 4`:

| Start | Kolejne wartości ładunku | Obsłużone stacje |
|---|---|---:|
| 0 | −2 (koniec próby) | 0 |
| 1 | −1 (koniec próby) | 0 |
| 2 | 2, 4, 2, 1 | 4 |

Od stacji `2` odwiedzamy po kolei stacje `2, 3, 0, 1`. Wynik to `(2, 4)`. Nie musimy już sprawdzać stacji `3`, bo nie znajdziemy lepszej liczby obsłużonych stacji niż `4`.

### Dlaczego to działa?

Pętla wewnętrzna symuluje dokładnie proces opisany w zadaniu. Przerywa się na pierwszej nieobsłużonej stacji, dzięki czemu dla danego startu otrzymujemy maksymalną liczbę stacji, które można obsłużyć bez przerwy. Pętla zewnętrzna sprawdza wszystkie możliwe początki, chyba że wcześniej osiągnie maksymalny możliwy wynik (`n`). Początki sprawdzamy rosnąco i aktualizujemy najlepszy wynik wyłącznie przy **ściśle większej** liczbie obsłużonych stacji, więc przy remisie pozostaje najmniejszy indeks.

### Złożoność

- Czasowa: `O(n²)` w najgorszym przypadku — najwyżej `n` prób po `n` kroków. Nawet jeśli kończymy po pierwszym pełnym okrążeniu, dla samych jedynek i pojemności `n // 2` wykonamy około `n² / 2` kroków.
- Pamięciowa: `O(1)` — przechowujemy jedynie kilka zmiennych (nie licząc wejścia).

**To rozwiązanie wystarcza w ramach pierwszych zajęć.** Wczesne zakończenie po pełnym okrążeniu oszczędza pracę, ale nie poprawia najgorszej złożoności.

## 3. Czy można rozwiązać to zadanie szybciej?

Istnieje rozwiązanie o złożoności czasowej `O(n)`, wykorzystujące sumy prefiksowe i kolejki monotoniczne. Techniki te wykraczają jednak poza zakres pierwszych zajęć, dlatego nie omawiamy tutaj tego algorytmu.

## 4. Przypadki brzegowe

| Zlecenia | Pojemność | Wynik | Uzasadnienie |
|---|---:|---|---|
| `[]` | 4 | `(-1, 0)` | Brak stacji. |
| `[-1, 5]` | 4 | `(-1, 0)` | Żadnego zlecenia nie da się obsłużyć od pustego wózka. |
| `[0, 0]` | 0 | `(0, 2)` | Zerowe zlecenia liczą się jako obsłużone. |
| `[3, 3]` | 4 | `(0, 1)` | Remis; wygrywa mniejszy indeks. |
| `[4]` | 4 | `(0, 1)` | Ładunek równy pojemności jest dozwolony. |
| `[0, 1, 0]` | 0 | `(2, 2)` | Poprawny obchód zawija się od końca do początku listy. |

Po wstawieniu rozwiązania do pliku `obchod_stacji.py` testy uruchomisz z głównego katalogu repozytorium poleceniem:

```bash
python -m pytest zaj1/obchod-stacji
```
