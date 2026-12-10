# Zadanie 1. Zbuduj wzór

Napisz funkcję `build_pattern(level)`, która rekurencyjnie buduje wzór o podanym poziomie.

## Wejście i wynik

`level` to liczba całkowita od `0` do `9`. Funkcja zwraca napis.

- Wzorem poziomu `0` jest pusty napis.
- Na każdym wyższym poziomie cyfra tego poziomu stoi w środku, a po obu jej stronach znajduje się wzór z poprzedniego poziomu. W napisie nie ma spacji.

## Przykłady

```python
build_pattern(0)  # ""
build_pattern(1)  # "1"
build_pattern(2)  # "121"
build_pattern(3)  # "1213121"
```

Wzór poziomu `3` powstaje jako `"121" + "3" + "121"`.

## Wskazówka

Cyfrę poziomu możesz zamienić na napis przez `str(level)`. Jak wykorzystasz wynik jednego wywołania dla poprzedniego poziomu w dwóch miejscach?

## Testy

Uruchom testy z głównego katalogu repozytorium.

```sh
python -m pytest zaj3/zbuduj-wzor
```
