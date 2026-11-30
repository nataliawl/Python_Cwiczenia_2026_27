# Wielomiany na bazie list powiązanych pojedynczo i posortowanych.
# Jeden węzeł listy reprezentuje jeden wyraz wielomianu i przechowuje współczynnik i stopień wyrazu wielomianu.
# Węzły na liście są posortowane względem stopnia wyrazu wielomianu.
# Należy zaimplementować działania i funkcje na wielomianach takie jak dla wielomianów gęstych.
# Należy zaimplementować następujące działania na wielomianach: dodawanie, odejmowanie, mnożenie,
# obliczanie wartości (Horner), porównywanie (==,!=), wyświetlanie, użycie nawiasów [] (odczyt współczynnika przy danej potędze x).
# Wielomiany są równe, gdy ich różnica jest wielomianem zerowym. Przydatne funkcje: is_zero(), degree() (stopień wielomianu).
from Zestaw_5.fracs import is_zero
from term import Term

#Gotowe:
#- Wyświetlanie (str i repr)
#- add_term i del_term
#- is_zero()/empty


class Poly:

	def __init__(self):
		self.length = 0
		self.head: Term = None
		self.tail: Term = None
		self.degree = -1

	def __str__(self):
		if self.is_zero(): return "0"
		poly_str = []
		term = self.head
		while True:
			poly_str.append(f"{term.value}x^{term.degree}")
			term = term.next_term
			if term is None: break

		return " + ".join(poly_str)


	def __repr__(self):
		return f"Poly({str(self)})"

	def __add__(self, other): pass
	def __sub__(self, other): pass
	def __mul__(self, other): pass
	def horner(self): pass

	def __eq__(self, other): pass
	def __ne__(self, other): pass
	def __getitem__(self, key): pass
	#def __setitem__(self, key, value): pass
	#def __delitem__(self, key): pass

	def is_zero(self):
		return self.length == 0
	def degree(self): pass
	def clear(self): pass
	def add_term(self, term: Term):
		if term is None: raise TypeError("term nie może być None!")
		if self.is_zero():
			self.head = self.tail = term
			self.length += 1
			self.degree = term.degree
		elif term.degree > self.degree:
			term.next_term = self.head
			self.head = term
			self.length += 1
		elif term.degree < self.tail.degree:
			self.tail.next_term = term
			self.tail = term
			self.length += 1
		else:
			pom_term = self.head
			while pom_term is not None:
				if term.degree == pom_term.degree:
					pom_term.value += term.value
					break
				elif pom_term.degree > term.degree > pom_term.next_term.degree:
					term.next_term = pom_term.next_term
					pom_term.next_term = term
					self.length += 1
					break
				else: pom_term = pom_term.next_term

	def del_term(self, degree):
		if is_zero(self): raise ValueError("Lista jest pusta!")
		if not self.if_degree(degree): raise ValueError("Nie ma elementu o tej potędze!")
		if degree == self.degree:
			if self.head == self.tail:
				self.head = self.tail = None
				self.length = 0
				self.degree = -1
			else:
				self.head = self.head.next_term
				self.length -= 1
				self.degree = self.head.degree
		else:
			before_term = self.head
			after_term = self.head.next_term
			while after_term.degree != degree:
				before_term = after_term
				after_term = after_term.next_term

			if degree == self.tail.degree:
				self.tail = before_term
			before_term.next_term = after_term.next_term
			self.length -= 1

	def if_degree(self, degree):
		pom_term = self.head
		while pom_term is not None:
			if degree == pom_term.degree:
				return True
			pom_term = pom_term.next_term

		return False



if __name__ == '__main__':
	test_poly = Poly()
	test_poly.add_term(Term(3, 3))
	test_poly.add_term(Term(1, 1))
	test_poly.add_term(Term(2, 2))
	print(repr(test_poly))
	test_poly.del_term(2)
	print(test_poly)

