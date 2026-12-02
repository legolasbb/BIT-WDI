# Zadanie 3. Równe bilanse — opracowanie

## 1. Analiza zadania

W liście `pomiary` szukamy dwóch spójnych fragmentów o tej samej sumie. Każdy musi mieć co najmniej dwa elementy, a między fragmentami musi pozostać dokładnie jeden pominięty element.

Najłatwiej zacząć od wyboru indeksu `s` pomijanego dnia. Wtedy pierwszy fragment musi kończyć się na indeksie `s - 1`, a drugi zaczynać się na indeksie `s + 1`. Pozostaje wybrać ich zewnętrzne granice: `l` i `p`.

```text
         l              s-1   s   s+1             p
         ↓               ↓    ↓    ↓              ↓
 ...  [  •   •   ...     • ]  X  [ •   ...   •    • ]  ...
         lewy fragment            prawy fragment
```

- Długość lewego fragmentu: `s - l`.
- Długość prawego fragmentu: `p - s`.
- Łączna długość bez pominiętego dnia: `(s - l) + (p - s) = p - l`.
- Jeśli lista ma długość `n`, dopuszczalne indeksy `s` to od `2` do `n - 3` włącznie — po obu stronach muszą zostać przynajmniej dwa elementy.

Szukamy największej **łącznej długości**, a nie największej sumy pomiarów ani dwóch fragmentów równej długości.

## 2. Rozwiązanie proste — brute force

### Pomysł

Sprawdzamy wszystkie możliwości:

1. Wybieramy pominięty dzień `s`.
2. Wybieramy początek lewego fragmentu `l`.
3. Dla każdego wyboru `l` sprawdzamy każdy koniec prawego fragmentu `p`.
4. Gdy sumy są równe, aktualizujemy najlepszą łączną długość.

Nie musimy za każdym razem sumować całego fragmentu od początku. Gdy go rozszerzamy o jeden element, wystarczy dodać ten element do poprzedniej sumy. Dzięki temu unikamy dodatkowych pętli.

### Kod

```python
def rowne_bilanse(pomiary: list[int]) -> int:
    n = len(pomiary)
    wynik = 0

    for s in range(2, n - 2):
        suma_lewa = pomiary[s - 1]

        for l in range(s - 2, -1, -1):
            suma_lewa += pomiary[l]
            suma_prawa = pomiary[s + 1]

            for p in range(s + 2, n):
                suma_prawa += pomiary[p]

                if suma_lewa == suma_prawa:
                    wynik = max(wynik, p - l)

    return wynik
```

W pierwszej iteracji pętli po `l` zmienna `suma_lewa` zawiera już sumę dwóch elementów: `pomiary[s - 2]` i `pomiary[s - 1]`. Analogicznie przy pierwszej iteracji pętli po `p` prawy fragment także ma długość dwa. Suma prawego fragmentu jest ustawiana od nowa dla każdego początku lewego fragmentu.

### Dlaczego działa?

Każdą dopuszczalną parę fragmentów możemy opisać trzema indeksami: `s`, `l` oraz `p`. Pętle przechodzą po wszystkich takich kombinacjach, zachowując wymaganą minimalną długość i dokładnie jednodniową przerwę.

Sumy bieżące zawsze odpowiadają aktualnym fragmentom. Jeżeli są równe, para spełnia warunki zadania, więc można uwzględnić jej długość w wyniku. Ponieważ żadna dopuszczalna para nie zostaje pominięta, otrzymujemy największą możliwą długość.

### Złożoność

- **Czas:** O(n³) — trzy zagnieżdżone pętle, każda mająca co najwyżej n iteracji.
- **Pamięć dodatkowa:** O(1) — przechowujemy tylko indeksy, dwie sumy i wynik.

Gdybyśmy zamiast sum bieżących liczyli na nowo sumy obu fragmentów za każdym razem (np. przez `sum(pomiary[l:s])`), pojedyncze sprawdzenie mogłoby kosztować O(n), a całe rozwiązanie O(n⁴).

## 3. Rozwiązanie bardziej optymalne — dwa wskaźniki

### Kluczowa obserwacja

Wszystkie liczby na wejściu są **dodatnie**. Oznacza to, że kiedy rozszerzamy fragment o kolejny dzień, jego suma zawsze rośnie.

Dla ustalonego dnia `s` zaczynamy od dwóch najkrótszych dozwolonych fragmentów: dwóch elementów bezpośrednio po jego lewej stronie i dwóch bezpośrednio po prawej.

- Jeśli suma lewego fragmentu jest mniejsza, rozszerzamy tylko lewy fragment.
- Jeśli suma prawego fragmentu jest mniejsza, rozszerzamy tylko prawy fragment.
- Jeśli sumy są równe, zapisujemy długość i rozszerzamy jeden z fragmentów, np. lewy, aby szukać kolejnych, dłuższych par.

Rozszerzanie fragmentu o większej sumie przy nierównych sumach tylko zwiększyłoby tę różnicę. Dzięki temu nie musimy sprawdzać każdej pary granic z osobna.

### Kod

```python
def rowne_bilanse(pomiary: list[int]) -> int:
    n = len(pomiary)
    wynik = 0

    for s in range(2, n - 2):
        l = s - 2
        p = s + 2
        suma_lewa = pomiary[l] + pomiary[l + 1]
        suma_prawa = pomiary[p - 1] + pomiary[p]

        while True:
            if suma_lewa == suma_prawa:
                wynik = max(wynik, p - l)

            if suma_lewa <= suma_prawa:
                if l == 0:
                    break
                l -= 1
                suma_lewa += pomiary[l]
            else:
                if p == n - 1:
                    break
                p += 1
                suma_prawa += pomiary[p]

    return wynik
```

### Przykład krok po kroku

Rozpatrzmy listę:

```text
indeksy:   0  1  2   3  4  5  6  7
pomiary:   9  2  3  99  1  1  3  9
```

Dla pominiętego dnia `s = 3` (wartość 99):

| l | p | Lewy fragment | Prawy fragment | Suma lewa | Suma prawa | Decyzja |
|---:|---:|---|---|---:|---:|---|
| 1 | 5 | [2, 3] | [1, 1] | 5 | 2 | Rozszerz prawy |
| 1 | 6 | [2, 3] | [1, 1, 3] | 5 | 5 | Zapisz długość 5, rozszerz lewy |
| 0 | 6 | [9, 2, 3] | [1, 1, 3] | 14 | 5 | Rozszerz prawy |
| 0 | 7 | [9, 2, 3] | [1, 1, 3, 9] | 14 | 14 | Zapisz długość 7, zakończ |

Wynik to 7: uwzględniamy wszystkie dni poza pominiętym.

Zauważ, że samo znalezienie pierwszej pary o równych sumach nie wystarczy. Zatrzymanie się przy sumach równych 5 dałoby zbyt mały wynik.

### Dlaczego działa?

Dla ustalonego dnia `s` wszystkie możliwe sumy lewego fragmentu, uporządkowane według rosnącej długości, tworzą ściśle rosnący ciąg. W taki sam sposób rosną możliwe sumy prawego fragmentu. Zadanie sprowadza się do znalezienia wszystkich wspólnych wartości tych dwóch ciągów.

Jeśli lewa suma wynosi 5, a prawa 8, to obecny lewy fragment nie może pasować do żadnego obecnego ani dłuższego prawego fragmentu: wszystkie takie prawe sumy wynoszą co najmniej 8. Możemy więc bezpiecznie rozszerzyć lewy fragment i zapomnieć o jego poprzedniej granicy. Symetrycznie postępujemy, kiedy prawa suma jest mniejsza.

Przy równości zapisujemy poprawny wynik. Każde dalsze rozszerzenie prawego fragmentu da sumę większą od obecnej lewej, więc ponownie możemy bezpiecznie przesunąć lewą granicę.

Jeżeli fragment, który należy rozszerzyć, dotarł już do końca listy, nie istnieje kolejna para o równych sumach dla danego `s`. Jeśli sumy przed próbą rozszerzenia były równe, długość tej pary została już zapisana.

W ten sposób żadne poprawne rozwiązanie nie zostanie pominięte, a sprawdzenie wszystkich możliwych `s` pozwoli znaleźć najlepszą łączną długość.

### Złożoność

- **Czas:** O(n²) — wybieramy O(n) pomijanych dni. Dla każdego z nich wskaźniki poruszają się tylko na zewnątrz, nigdy się nie cofają; łącznie możemy je przesunąć co najwyżej O(n) razy.
- **Pamięć dodatkowa:** O(1) — nie tworzymy nowych list ani tablic pomocniczych.

Obecność dwóch wskaźników nie oznacza dwóch zagnieżdżonych pętli. W każdej iteracji pętli `while` przesuwamy tylko jeden wskaźnik o jeden element albo przerywamy pętlę.

## 4. Przypadki brzegowe

| Wejście | Wynik | Powód |
|---|---:|---|
| `[]` | 0 | Nie ma żadnego fragmentu. |
| `[1, 2, 2, 1]` | 0 | Potrzeba co najmniej pięciu elementów (2 + 1 + 2). |
| `[1, 2, 9, 2, 1]` | 4 | Najkrótsza dopuszczalna para. |
| `[1, 2, 8, 3, 4]` | 0 | Sumy nie są równe. |
| `[2, 3, 99, 1, 1, 3]` | 5 | Fragmenty mogą mieć różne długości. |
| `[9, 2, 3, 99, 1, 1, 3, 9]` | 7 | Trzeba szukać dalej po znalezieniu pierwszej pary. |

W obu wersjach, jeśli lista ma mniej niż pięć elementów, pętla `for s in range(2, n - 2)` nie wykona się ani razu. Funkcja zwróci początkowy wynik 0.

Uwaga: rozwiązanie z dwoma wskaźnikami korzysta z tego, że wszystkie liczby są dodatnie. Po dopuszczeniu liczb ujemnych sumy nie musiałyby rosnąć, więc nie można byłoby bezpiecznie odrzucać kolejnych kombinacji na podstawie samego porównania sum.

## 5. Porównanie rozwiązań

| Rozwiązanie | Złożoność czasowa | Pamięć dodatkowa |
|---|---:|---:|
| Brute force z bieżącymi sumami | O(n³) | O(1) |
| Dwa wskaźniki | O(n²) | O(1) |

Optymalizacja nie polega tu na szybszym liczeniu sum, bo obie wersje aktualizują je w stałym czasie. Kluczowe jest pomijanie par fragmentów, które z pewnością nie mogą spełnić warunku równości.

Każde rozwiązanie można samodzielnie wkleić do `rowne_bilanse.py` i sprawdzić poleceniem:

```bash
python -m pytest zaj1/rowne-bilanse
```
