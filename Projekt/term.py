class Term:
    """Klasa reprezentująca jednomian wielomianu."""

    def __init__(self, value=None, degree=0, next_term=None):
        self.value = value
        self.degree = degree
        self.next_term = next_term

    def __str__(self):
        return f"({self.value}, {self.degree})"

    def __repr__(self):
        return f"Term{str(self)}"

    def __eq__(self, other):
        return self.value == other.value and self.degree == other.degree

    def __ne__(self, other):
            return not self == other