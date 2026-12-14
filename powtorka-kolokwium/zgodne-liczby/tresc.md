# Zgodne liczby

Zadanie 1A z kolokwium WDI z 16 listopada 2023 r., opracowane na potrzeby zajęć BIT WDI.

Dwie liczby są **zgodne**, gdy mają taki sam zbiór dzielników pierwszych. Wystarczy, że dany dzielnik występuje w rozkładzie obu liczb, niezależnie od tego, ile razy się pojawia. Na przykład 6 i 24 są zgodne, bo obie liczby mają dzielniki pierwsze 2 i 3. Liczby 6 i 8 mają różne zbiory dzielników pierwszych.

## Wejście i wynik

Napisz funkcję `count_compatible(values)`. Parametr `values` jest listą liczb całkowitych z zakresu od 2 do 999 włącznie.

Sąsiadami elementu na pozycji `index` są elementy odległe o jedną lub dwie pozycje w dowolną stronę. Na końcach listy bierzesz pod uwagę wyłącznie istniejące pozycje.

Zwróć liczbę pozycji mających co najmniej jednego zgodnego sąsiada. Każdą pozycję licz tylko raz, nawet jeśli ma kilku zgodnych sąsiadów. Dla listy pustej lub jednoelementowej zwróć `0`. Możesz modyfikować listę wejściową.

## Przykład

```python
count_compatible([6, 5, 24, 8])  # 2
```

Elementy 6 i 24 są zgodne i dzielą je dwie pozycje. Pozostałe elementy nie mają zgodnych sąsiadów.

## Testy

Uruchom z głównego katalogu repozytorium.

```sh
python -m pytest powtorka-kolokwium/zgodne-liczby
```
