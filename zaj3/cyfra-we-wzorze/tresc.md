# Zadanie 3. Cyfra we wzorze

Korzystamy z tego samego wzoru co w zadaniu [Zbuduj wzór](../zbuduj-wzor/tresc.md). Napisz funkcję rekurencyjną `pattern_digit(level, index)`, która zwraca cyfrę na podanej pozycji. Rozwiąż zadanie bez budowania całego wzoru.

## Wejście i wynik

`level` to liczba całkowita od `1` do `9`, a `index` to indeks znaku, liczony od `0`. Możesz założyć, że podana pozycja istnieje. Zwróć cyfrę jako jednoznakowy napis.

## Przykłady

```python
# Wzór poziomu 3 to "1213121".
pattern_digit(3, 0)  # "1"
pattern_digit(3, 3)  # "3"
pattern_digit(3, 5)  # "2"
```

## Testy

Uruchom testy z głównego katalogu repozytorium.

```sh
python -m pytest zaj3/cyfra-we-wzorze
```
