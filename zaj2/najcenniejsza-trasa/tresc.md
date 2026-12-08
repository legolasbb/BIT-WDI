# Zadanie 4. Najcenniejsza trasa

Zadanie dodatkowe.

Robot badawczy porusza się po prostokątnej planszy. Każde pole ma przypisaną wartość punktową, która może oznaczać zysk albo stratę. Robot zaczyna w lewym górnym rogu i musi dotrzeć do prawego dolnego rogu. W każdym kroku może przesunąć się o jedno pole w prawo albo o jedno pole w dół.

Napisz funkcję `najcenniejsza_trasa(board)`, która wyznaczy największy możliwy wynik robota.

## Wejście

`board` to niepusta prostokątna lista list liczb całkowitych. Każdy wiersz ma tę samą dodatnią długość. Plansza może mieć tylko jeden wiersz, jedną kolumnę lub jedno pole.

Nie modyfikuj przekazanej planszy.

## Wyjście

Funkcja ma zwrócić największą możliwą sumę wartości pól odwiedzonych przez robota, uwzględniając pole startowe i końcowe. Wynik może być ujemny. Nie trzeba zwracać współrzędnych trasy.

Robot nie może opuścić planszy, przeskakiwać pól ani poruszać się po przekątnej.

## Przykłady

### Przykład 1

```python
board = [
    [2, 3, 1, 8],
    [1, 9, 2, 1],
    [3, 6, 5, 2],
    [4, 1, 7, 3],
]

najcenniejsza_trasa(board)  # 35
```

Jedna z tras o największej sumie prowadzi przez pola o wartościach 2, 3, 9, 6, 5, 7 i 3.

### Przykład 2

```python
najcenniejsza_trasa([
    [-1, -2],
    [-5, -3],
])  # -6
```

Robot powinien przesunąć się najpierw w prawo, a następnie w dół.

## Wskazówka

Zastanów się, czy wyniki obliczone dla krótszych tras mogą pomóc Ci uniknąć powtarzania tych samych obliczeń.

## Testy

Uruchom testy z głównego katalogu repozytorium.

```bash
python -m pytest zaj2/najcenniejsza-trasa
```
