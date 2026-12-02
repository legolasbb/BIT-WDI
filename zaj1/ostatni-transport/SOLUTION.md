# Zadanie 1. Ostatni transport — opracowanie

## Na czym polega problem?

Dla listy dodatnich mas `masy` szukamy spójnego fragmentu o największej sumie nieprzekraczającej `udzwig`. Nie musimy zwracać indeksów fragmentu, tylko jego sumę. Jeśli żaden niepusty fragment nie spełnia warunku, zwracamy `0`.

Najważniejsza obserwacja: wszystkie masy są **dodatnie**. Dołożenie paczki do fragmentu zawsze zwiększa jego sumę, a usunięcie paczki zawsze ją zmniejsza. Dzięki temu możemy pomijać fragmenty, które na pewno przekroczą udźwig.

## 1. Rozwiązanie proste (brute force) — O(n²)

### Pomysł

Sprawdzamy wszystkie możliwe początki fragmentu i dla każdego z nich rozszerzamy fragment o kolejne elementy w prawo.

- `lewy` — indeks pierwszej paczki,
- `prawy` — indeks ostatniej paczki,
- `suma` — bieżąca suma od pozycji `lewy` do `prawy` włącznie,
- `najlepsza` — największa dotąd znaleziona suma mieszcząca się w limicie.

Dla każdego nowego początku zerujemy bieżącą sumę. Nie zerujemy natomiast najlepszego wyniku: musi pamiętać rezultat ze wszystkich prób.

### Kod

```python
def ostatni_transport(masy, udzwig):
    najlepsza = 0
    n = len(masy)

    for lewy in range(n):
        suma = 0

        for prawy in range(lewy, n):
            suma += masy[prawy]

            if suma > udzwig:
                break

            if suma > najlepsza:
                najlepsza = suma

    return najlepsza
```

### Dlaczego działa?

Dla ustalonego początku rozpatrujemy kolejno wszystkie możliwe końce, zaczynając od fragmentu jednoelementowego. Jeżeli suma przekroczy udźwig, możemy zakończyć wewnętrzną pętlę: przez dodatniość mas każdy dłuższy fragment o tym samym początku będzie jeszcze cięższy. Nie pomijamy w ten sposób żadnego dopuszczalnego rozwiązania.

Przykładowo dla `masy = [4, 2, 6, 3, 5]` i `udzwig = 10`:

| Początek | Kolejne dopuszczalne sumy | Pierwsza suma przekraczająca limit |
| --- | --- | --- |
| 0 | 4, 6 | 12 |
| 1 | 2, 8 | 11 |
| 2 | 6, 9 | 14 |
| 3 | 3, 8 | — |
| 4 | 5 | — |

Największa dopuszczalna suma to `9` (fragment `[6, 3]`).

### Złożoność

Niech `n = len(masy)`.

- **Czas: O(n²)**. Gdy cały transport mieści się w limicie, wykonujemy łącznie `n + (n-1) + ... + 1 = n(n+1)/2` iteracji wewnętrznej pętli.
- **Pamięć dodatkowa: O(1)**. Przechowujemy tylko indeksy i kilka zmiennych.

Można by dla każdej pary indeksów obliczać od nowa sumę fragmentu, np. za pomocą `sum(masy[lewy:prawy+1])`. Taka wersja miałaby w najgorszym przypadku złożoność O(n³), ponieważ samo sumowanie kosztuje O(n). Aktualizując bieżącą sumę, unikamy ponownego przechodzenia po tych samych paczkach.

## 2. Rozwiązanie optymalne — przesuwane okno (sliding window), O(n)

### Pomysł

Zamiast dla każdego nowego początku ponownie dodawać te same paczki, utrzymujemy jedno przesuwane okno, czyli fragment ograniczony dwoma indeksami.

1. Przesuwamy prawą granicę o jedną pozycję i dodajemy nową paczkę do sumy.
2. Dopóki suma przekracza udźwig, usuwamy paczki z lewej strony, odejmując ich masy i przesuwając lewą granicę.
3. Gdy suma znów mieści się w limicie, porównujemy ją z najlepszym wynikiem.

Obie granice przesuwają się wyłącznie w prawo. Gdy nowa paczka sama przekracza limit, możemy usunąć również ją i otrzymać puste okno o sumie `0`.

### Kod

```python
def ostatni_transport(masy, udzwig):
    if udzwig <= 0:
        return 0

    lewy = 0
    suma = 0
    najlepsza = 0

    for prawy in range(len(masy)):
        suma += masy[prawy]

        while suma > udzwig:
            suma -= masy[lewy]
            lewy += 1

        if suma > najlepsza:
            najlepsza = suma

    return najlepsza
```

Pętlę `while` stosujemy zamiast `if`, ponieważ może być konieczne usunięcie więcej niż jednej paczki. Dla listy `[1, 4, 4]` i udźwigu `6` po dodaniu ostatniej paczki suma wynosi `9`. Usunięcie samej jedynki dałoby wciąż za dużo, bo `8`. Trzeba usunąć jeszcze jedną paczkę o masie `4`.

### Przykład krok po kroku

Dla `masy = [4, 2, 6, 3, 5]`, `udzwig = 10`:

| prawy | Dodana masa | Suma przed usuwaniem | Usunięte masy | lewy po usuwaniu | Aktualne okno | Suma | Najlepsza |
| ---: | ---: | ---: | --- | ---: | --- | ---: | ---: |
| 0 | 4 | 4 | — | 0 | [4] | 4 | 4 |
| 1 | 2 | 6 | — | 0 | [4, 2] | 6 | 6 |
| 2 | 6 | 12 | 4 | 1 | [2, 6] | 8 | 8 |
| 3 | 3 | 11 | 2 | 2 | [6, 3] | 9 | 9 |
| 4 | 5 | 14 | 6 | 3 | [3, 5] | 8 | 9 |

Wynik to `9`.

### Dlaczego działa?

Po zakończeniu wewnętrznej pętli okno zawiera najcięższy dopuszczalny fragment kończący się na aktualnym indeksie `prawy` (lub jest puste):

- Każdy początek położony na lewo od `lewy` został wcześniej odrzucony, ponieważ odpowiadający mu fragment przekroczył udźwig. Dodawanie kolejnych dodatnich mas nie może go uczynić lżejszym.
- Każdy początek położony na prawo od `lewy` daje krótszy fragment kończący się w tym samym miejscu, zatem ma mniejszą sumę.

Otrzymujemy więc najlepszą możliwą sumę dla każdego prawego końca. Wystarczy zapamiętać maksimum spośród tych sum.

Ważne: metoda opiera się na dodatnich masach. Gdyby dopuszczono wartości ujemne, rozszerzenie fragmentu mogłoby zmniejszyć sumę i odrzucony wcześniej początek mógłby znów stać się użyteczny.

### Złożoność

- **Czas: O(n)**. Prawa granica przechodzi przez listę raz. Lewa granica również przesuwa się najwyżej `n` razy w całym wykonaniu, mimo że pętla `while` jest zagnieżdżona w pętli `for`. Każdą paczkę dodajemy najwyżej raz i usuwamy najwyżej raz.
- **Pamięć dodatkowa: O(1)**. Nie tworzymy kopii listy ani osobnej listy elementów okna.

To asymptotycznie optymalny czas w najgorszym przypadku: może być konieczne odczytanie wszystkich mas, aby nie przeoczyć paczki idealnie wypełniającej udźwig.

## Przypadki brzegowe

| Wywołanie | Wynik | Uzasadnienie |
| --- | ---: | --- |
| `ostatni_transport([], 10)` | 0 | Brak paczek. |
| `ostatni_transport([3, 5], 0)` | 0 | Żadna dodatnia masa nie mieści się w limicie. |
| `ostatni_transport([7, 9], 5)` | 0 | Wszystkie paczki są zbyt ciężkie. |
| `ostatni_transport([5], 5)` | 5 | Dopuszczamy sumę równą udźwigowi. |
| `ostatni_transport([2, 9, 3], 5)` | 3 | Nie wolno ominąć środkowej paczki i wybrać [2, 3]. |
| `ostatni_transport([10, 2, 3], 5)` | 5 | Zbyt ciężka paczka nie przekreśla kolejnych fragmentów. |

## Podsumowanie

| Podejście | Czas (najgorszy przypadek) | Pamięć dodatkowa |
| --- | --- | --- |
| Brute force z aktualizacją sumy | O(n²) | O(1) |
| Przesuwane okno | O(n) | O(1) |

Oba rozwiązania realizują tę samą funkcję. Pierwsze jest dobrym punktem wyjścia: pokazuje, jakie fragmenty musimy rozpatrzyć. Drugie wykorzystuje dodatniość mas oraz to, że sąsiednie fragmenty mają wspólne elementy, dzięki czemu ograniczamy liczbę operacji.

Po wklejeniu jednej z wersji do modułu ćwiczenia można uruchomić testy z głównego katalogu repozytorium poleceniem `python -m pytest zaj1/ostatni-transport`.
