import random
class RandomQueue:

	def __init__(self, size=10):  # wersja z ograniczeniem na rozmiar
		if size <= 0:
			raise ValueError("Rozmiar kolejki musi być większy od zera!")
		self.items = size * [None]
		self.n = 0
		self.size = size

	def insert(self, item):   # wstawia element w czasie O(1)
		if self.is_full(): raise IndexError("Kolejka jest pełny - usuń element z kolejki przed dodaniem nowego!")
		self.items[self.n] = item
		self.n += 1

	def remove(self):  # zwraca losowy element w czasie O(1)
		if self.is_empty(): raise IndexError("Kolejka jest pusta - nie istnieje element do usunięcia!")
		idx = random.randrange(0, self.n )
		removed = self.items[idx]
		self.items[idx] = self.items[self.n - 1]
		self.items[self.n - 1] = None
		self.n -= 1
		return removed

	def is_empty(self):
		return self.n == 0

	def is_full(self):
		return self.n == self.size

	def clear(self):
		self.items = self.size * [None]
		self.n = 0