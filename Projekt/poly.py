from term import Term

class Poly:
	def __init__(self, terms=None):
		self.length = 0
		self.head: Term = None
		self.tail: Term = None
		if terms:
			for term in terms:
				self.add_term(Term(term.value, term.degree))

	@property
	def degree(self):
		if self.head is None:
			return 0
		return self.head.degree

	def clear(self):
		self.head = None
		self.tail = None
		self.length = 0

	def __getitem__(self, key):
		if not self.if_degree(key) or self.empty():
			return 0

		pom_term = self.head
		while pom_term.degree != key:
			pom_term = pom_term.next_term

		return pom_term.value

	def add_term(self, term: Term):
		if term is None:
			raise TypeError("term nie może być None!")
		if term.value == 0:
			return

		if self.empty():
			self.head = self.tail = term
			self.length += 1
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
				elif pom_term.next_term is not None and pom_term.degree > term.degree > pom_term.next_term.degree:
					term.next_term = pom_term.next_term
					pom_term.next_term = term
					self.length += 1
					break
				else:
					pom_term = pom_term.next_term
		print(str(self))
		if self[term.degree] == 0:
			self.del_term(term.degree)

	def del_term(self, degree):
		if self.empty():
			raise ValueError("Lista jest pusta!")
		if not self.if_degree(degree):
			raise ValueError("Nie ma elementu o tej potędze!")

		if degree == self.degree:
			if self.head == self.tail:
				self.clear()
			else:
				self.head = self.head.next_term
				self.length -= 1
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

	def empty(self):
		return self.length == 0

	def __str__(self):
		if self.empty():
			return "0"

		poly_str = []
		term = self.head
		while True:
			if term.degree == self.degree:
				poly_str.append(f"{term.value}x^{term.degree}")
			elif term.degree == 0:
				if term.value < 0:
					poly_str.append(f"- {term.value}")
				else:
					poly_str.append(f"+ {term.value}")
			elif term.value < 0:
				poly_str.append(f"- {abs(term.value)}x^{term.degree}")
			else:
				poly_str.append(f"+ {term.value}x^{term.degree}")
			term = term.next_term
			if term is None:
				break

		return " ".join(poly_str)

	def __repr__(self):
		repr_terms = []
		pom_term = self.head
		while pom_term is not None:
			repr_terms.append(repr(pom_term))
			pom_term = pom_term.next_term
		return f"Poly([{', '.join(repr_terms)}])"

	def __add__(self, other):
		if not isinstance(other, Poly):
			raise TypeError("Można dodawać do siebie tylko obiekty klasy Poly!")
		new_poly = Poly()

		self_term = self.head
		while self_term is not None:
			new_poly.add_term(Term(self_term.value, self_term.degree))
			self_term = self_term.next_term

		other_term = other.head
		while other_term is not None:
			new_poly.add_term(Term(other_term.value, other_term.degree))
			other_term = other_term.next_term

		return new_poly

	def __sub__(self, other):
		if not isinstance(other, Poly):
			raise TypeError("Można odejmować od siebie tylko obiekty klasy Poly!")
		new_poly = Poly()

		self_term = self.head
		while self_term is not None:
			new_poly.add_term(Term(self_term.value, self_term.degree))
			self_term = self_term.next_term

		other_term = other.head
		while other_term is not None:
			new_poly.add_term(Term(-other_term.value, other_term.degree))
			other_term = other_term.next_term

		return new_poly

	def __mul__(self, other):
		if not isinstance(other, Poly):
			raise TypeError("Można mnożyć ze sobą tylko obiekty klasy Poly!")


		new_poly = Poly()
		if self.empty() or other.empty():
			return new_poly

		self_term = self.head
		while self_term is not None:
			other_term = other.head
			while other_term is not None:
				new_poly.add_term(Term(self_term.value * other_term.value, self_term.degree + other_term.degree))
				other_term = other_term.next_term
			self_term = self_term.next_term

		return new_poly

	def horner(self, value):
		if self.empty():
			return 0
		pom_term = self.head.next_term
		result = self.head.value
		for i in range(1, self.degree + 1):
			if pom_term is not None and pom_term.degree == self.degree - i :
				result = result * value + pom_term.value
				pom_term = pom_term.next_term
			else:
				result *= value

		return result

	def __eq__(self, other):
		new_poly = self - other
		if new_poly.empty():
			return True

		return False

	def __ne__(self, other):
		return not self == other

	def __iter__(self):
		pom_term = self.head
		while pom_term is not None:
			yield Poly([Term(pom_term.value, pom_term.degree)])
			pom_term = pom_term.next_term


