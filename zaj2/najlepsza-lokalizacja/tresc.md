# Zadanie 1. Najlepsza lokalizacja

Firma planuje otworzyć punkt usługowy. Na mapie zapisano liczbę potencjalnych klientów w poszczególnych obszarach. Wartości ujemne oznaczają, że dany obszar zmniejsza opłacalność lokalizacji. Firma chce wybrać miejsce, w którego najbliższym otoczeniu łączna wartość jest największa.

Napisz funkcję `najlepsza_lokalizacja(grid)`.

## Wejście

- `grid` — niepusta prostokątna lista dwuwymiarowa liczb całkowitych. Wszystkie wiersze mają jednakową, dodatnią długość.

Sąsiadami pola są pola stykające się z nim bokiem lub narożnikiem. Pole może mieć maksymalnie ośmiu sąsiadów. Na krawędziach i w narożnikach mapy uwzględniamy tylko istniejące pola.

## Wyjście

Zwróć krotkę `(row, col)` określającą położenie pola, dla którego suma wartości sąsiadów jest największa. Nie dodawaj wartości samego wybranego pola.

Indeksy wierszy i kolumn zaczynają się od zera. Przy remisie wybierz pole o najmniejszym indeksie wiersza, a następnie o najmniejszym indeksie kolumny. Dla mapy o jednym polu suma jego sąsiadów wynosi zero.

Nie modyfikuj mapy wejściowej.

## Przykłady

```python
najlepsza_lokalizacja([
    [1, 2, 3],
    [4, 1, 5],
    [6, 7, 8],
])  # (1, 1)
```

Suma wartości ośmiu sąsiadów środkowego pola wynosi 36 i jest największa.

```python
najlepsza_lokalizacja([
    [2, -1, 3, 4],
])  # (0, 1)
```

Pole o indeksach `(0, 1)` ma dwóch sąsiadów o wartościach 2 i 3, a ich suma wynosi 5.

## Testy

Uruchom testy z głównego katalogu repozytorium.

```bash
python -m pytest zaj2/najlepsza-lokalizacja
```
