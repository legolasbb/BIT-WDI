# Najkrótszy cykl skoków

Zadanie 2B z kolokwium WDI z 15 grudnia 2025 r., opracowane na potrzeby zajęć BIT WDI.

Poruszasz się po liście liczb. Wartość na bieżącej pozycji określa długości dozwolonych skoków i ich kierunek. Szukasz najkrótszej drogi powrotnej do punktu startu.

## Wejście i wynik

Napisz funkcję `cycle(values, start)`. Parametr `values` to niepusta lista liczb całkowitych większych od 1, a `start` to istniejący indeks, liczony od zera.

Jeśli stoisz na pozycji `index`, możesz wybrać jako długość skoku dodatni dzielnik pierwszy liczby `values[index]`, który jest od niej mniejszy.

- Jeśli bieżąca liczba jest parzysta, dodajesz długość skoku do indeksu.
- Jeśli bieżąca liczba jest nieparzysta, odejmujesz długość skoku od indeksu.

Możesz lądować wyłącznie na pozycjach istniejących w liście. Liczy się wartość na polu, z którego skaczesz, a nie wartości na polach mijanych po drodze.

Zwróć najmniejszą dodatnią liczbę skoków potrzebnych do powrotu na indeks `start`. Jeśli nie da się wrócić w mniej niż 10 skokach, zwróć `0`.

## Przykład

```python
cycle([6, 2, 2, 9], 0)  # 2
```

Z indeksu 0 możesz skoczyć na indeks 3, bo 3 jest dzielnikiem pierwszym liczby 6. Na indeksie 3 stoi nieparzysta liczba 9, więc skok o 3 w lewo prowadzi z powrotem na indeks 0.

## Testy

Uruchom z głównego katalogu repozytorium.

```sh
python -m pytest powtorka-kolokwium/najkrotszy-cykl
```
