# Opis i zawartość projektu

Autorka: Natalia Wlodyka,                               01.12.2026

Katolog **Projekt** zawiera klasy implementujące w języku Python **wielomiany
na bazie list powiązanych pojedynczo i posortowanych**.
 
Katolog zawiera nastepujace programy:
- term.py: zawiera implementację klasy Term, 
- poly.py: zawiera implementację klasy Poly,
- test_term_poly.py: zawiera klasy TestTerm i TestPoly, testujące klasy 
wymienione powyżej za pomocą modułu **pytest**.

# Klasa Term

## Opis
Klasa Term implementuje jednomian będący częścią wielomianu.

## Atrybuty
- value: współczynnik jednomianu
- degree: stopień jednomianu
- next_term: wskaźnik na kolejny jednomian

## Funkcje

- \_\_str__: zwraca string przedstawiający jednomian: "(value, degree)" 
- \_\_repr__: zwraca string przedstawiający jednomian: "Term(value, degree)" 
- \_\_eq__: sprawdza, czy jednomiany są sobie równe
- \_\_ne__: sprawdza, czy jednomiany są od siebie różne

# Klasa Poly:

## Opis
Klasa Poly implementuje za pomocą klasy Term wielomiany na bazie list
powiązanych pojedynczo i posortowanych. 

## Atrybuty
- head, tail: wskaźniki na pierwszy i ostatni jednomian wielomianu
- length: liczba jednomianów w wielomianie

## Funkcje

- \_\_add__: dodawanie dwóch wielomianów np. poly3 = poly1 + poly2
- \_\_sub__: odejmowanie wielomianów np. poly3 = poly1 - poly2
- \_\_mul__: mnożenie wielomianów np. poly3 = poly1 * poly2
- \_\_eq__ i \_\_ne__: porównywanie dwóch wielomianow poprzez
odjęcie jednego od drugiego
- horner: wyliczanie wartości wielomianu dla danej wartości/x
- \_\_str__: wyświetlanie wielomianu np. "10*x^4 + 2*x^3 + 5*x^2 + 6*x^1"
- \_\_repr__: zwraca string przedstawiający jednomian: "Poly([Term($value_1$, $degree_1$), Term($value_2$, $degree_2$), ... , Term($value_n$, $degree_n$)])", gdzie $n$ to liczba jednomianów w wielomianie
- add_term: dodawanie jednomianu do istniejącego wielomianu. Funkcja służy
do wstępnego tworzenia wielomianów
- del_term: usuniecie jednomianu z istniejącego wielomianu
- empty: sprawdza, czy wielomian nie zawiera jednomianów
- if_degree: sprawdza, czy wielomian zawiera jednomian o danym stopniu
- \_\_getitem__: odczytuje współczynnik dla danego stopnia (zwraca 0, jeśli jednomian o danym stopniu nie istnieje)
- degree: zwraca stopień wielomianu
- clear: "czyści" wielomian
- \_\_iter__ : iterator, który zwraca kolejne jednomiany wielomianu jako obiekty klasy Poly

