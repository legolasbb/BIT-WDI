# Mosty między wyspami

Zadanie 3A z kolokwium WDI z 13 stycznia 2025 r., opracowane na potrzeby zajęć BIT WDI.

Na kwadratowej mapie oceanu trzeba znaleźć najtańsze miejsce na budowę mostu między dwiema różnymi wyspami.

## Wejście i wynik

Napisz funkcję `bridge(board)`. Parametr `board` jest kwadratową listą list liczb całkowitych. Dodatnia wartość pola oznacza numer wyspy. Wyspa może zajmować więcej niż jedno pole i wszystkie jej pola mają ten sam numer. Ujemna wartość oznacza ocean, a jej wartość bezwzględna to głębokość. Na mapie nie ma zer.

Most biegnie wzdłuż jednego wiersza lub jednej kolumny. Jego końce leżą na polach dwóch różnych wysp, a pomiędzy nimi musi być co najmniej jedno pole oceanu. Wszystkie pola pomiędzy końcami muszą być polami oceanu. Koszt mostu to suma głębokości na tych polach.

Zwróć krotkę z numerami wysp, które można połączyć mostem o najmniejszym koszcie. Kolejność numerów jest dowolna. Jeśli kilka par daje ten sam najmniejszy koszt, wystarczy dowolna z nich. Możesz założyć, że da się zbudować co najmniej jeden most.

## Przykład

```python
board = [
    [1, -2, 2],
    [-8, -8, -1],
    [3, -5, 3],
]
bridge(board)  # (2, 3) lub (3, 2)
```

Najtańszy most biegnie w ostatniej kolumnie i kosztuje 1.

## Testy

Uruchom z głównego katalogu repozytorium.

```sh
python -m pytest powtorka-kolokwium/mosty-miedzy-wyspami
```
