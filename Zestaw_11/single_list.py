from node import Node

class SingleList:
    """Klasa reprezentująca całą listę jednokierunkową."""

    def __init__(self):
        self.length = 0   # nie trzeba obliczać za każdym razem
        self.head : Node = None
        self.tail: Node = None

    def __iter__(self):
        # Przy tworzeniu iteratora trzeba mieć zmienną, która będzie pamiętać stan.
        # Przy kolejnym tworzeniu iteratora będzie ustawianie na początek.
        # Iterator będzie odświeżony do nowej iteracji po liście.
        self.current = self.head
        return self

    def __next__(self):
        if self.current:
            node = self.current
            self.current = self.current.next
            return node.data
        else:  # self.current is None
            raise StopIteration

    def is_empty(self):
        return self.length == 0

    def count(self):   # tworzymy interfejs do odczytu
        return self.length

    def insert_head(self, node):
        if self.head:   # dajemy na początek listy
            node.next = self.head
            self.head = node
        else:   # pusta lista
            self.head = self.tail = node
        self.length += 1

    def insert_tail(self, node):   # klasy O(1)
        if self.head:   # dajemy na koniec listy
            self.tail.next = node
            self.tail = node
        else:   # pusta lista
            self.head = self.tail = node
        self.length += 1

    def remove_head(self):   # klasy O(1)
        if self.is_empty():
            raise ValueError("pusta lista")
        node = self.head
        if self.head == self.tail:   # self.length == 1
            self.head = self.tail = None
        else:
            self.head = self.head.next
        node.next = None   # czyszczenie łącza
        self.length -= 1
        return node   # zwracamy usuwany node

    #Funkcje z zadania 11.1

    def remove_tail(self):  # klasy O(n)
        # Zwraca cały węzeł, skraca listę.
        if self.is_empty(): # Dla pustej listy rzuca wyjątek ValueError.
            raise ValueError("Pusta lista")

        new_tail = self.head
        if self.head == self.tail:
            self.head = self.tail = None
            self.length -= 1
            return new_tail

        while new_tail.next != self.tail:
            new_tail = new_tail.next

        new_tail.next = None
        old_tail = self.tail
        self.tail = new_tail
        self.length -= 1
        return old_tail



    def join(self, other): # klasy O(1)
    # Węzły z listy other są przepinane do listy self na jej koniec.
    # Po zakończeniu operacji lista other ma być pusta.
        if other.is_empty():
            return self
        elif self.is_empty():
            self.head = other.head
            self.tail = other.tail
            self.length = other.length
        else:
            self.tail.next = other.head
            self.tail = other.tail
            self.length += other.length
        other.clear()
        return self

    def clear(self): # czyszczenie listy
        self.length = 0
        self.head = None
        self.tail = None