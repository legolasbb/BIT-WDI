# Zadanie 2. Liczby w pudełkach

Pudełko to lista, w której mogą znajdować się liczby całkowite i kolejne pudełka. Napisz funkcję `sum_boxes(box)`, która zwraca sumę wszystkich liczb w pudełku, również tych schowanych w środku innych pudełek.

## Wejście i wynik

`box` to lista. Każdy element jest liczbą całkowitą lub listą o tej samej budowie. Pudełka mogą mieć do 100 poziomów zagnieżdżenia, licząc od pudełka zewnętrznego. Liczby mogą być także ujemne. Puste pudełko daje sumę `0`.

Użyj rekurencji do obliczania sumy wewnątrz napotkanych pudełek. Do przejrzenia zawartości jednego pudełka możesz użyć pętli `for`.

## Przykłady

```python
sum_boxes([2, [3, [4]], [], 1])  # 10, bo 2 + 3 + 4 + 1 = 10
sum_boxes([[[]], []])            # 0
sum_boxes([[5, -8], 1])          # -2
```

## Jak rozpoznać pudełko?

`isinstance(element, list)` sprawdza, czy `element` jest listą. Zwraca `True` dla listy, także pustej, a w przeciwnym razie zwraca `False`.

```python
isinstance([3, [4]], list)  # True
isinstance([], list)        # True
isinstance(3, list)         # False
```

Spójrz na `[2, [3, [4]], [], 1]`. Jeśli znasz już sumę liczb w `[3, [4]]`, jak wykorzystasz ją do obliczenia sumy całego pudełka?

## Testy

Uruchom testy z głównego katalogu repozytorium.

```sh
python -m pytest zaj3/liczby-w-pudelkach
```
