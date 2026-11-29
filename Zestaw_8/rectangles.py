from points import Point

class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        # Chcemy, aby x1 < x2, y1 < y2.
        if x1 >= x2 or y1 >= y2:
            raise ValueError("Górny róg musi być wyżej od dolnego")

        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    @classmethod
    def from_points(cls, points):
        if sum(1 for point in points) != 2:
            return ValueError("W krotce muszą się znajdować dwa punkty!")
        if points[0].x >= points[1].x or points[0].y >= points[1].y:
            raise ValueError("Górny róg musi być wyżej od dolnego")
        return cls(points[0].x, points[0].y, points[1].x, points[1].y)

    @property
    def top(self):
        return self.pt2.y

    @property
    def left(self):
        return self.pt1.x

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def right(self):
        return self.pt2.x

    @property
    def width(self):
        return abs(self.pt2.x - self.pt1.x)

    @property
    def height(self):
        return abs(self.pt2.y - self.pt1.y)

    @property
    def topleft(self):
        return Point(self.pt1.x, self.pt2.y )

    @property
    def topright(self):
        return self.pt2

    @property
    def bottomleft(self):
        return self.pt1

    @property
    def bottomright(self):
        return Point(self.pt2.x, self.pt1.y)

    @property
    def center(self):
        center_pt = self.pt1 + self.pt2
        return Point(center_pt.x / 2, center_pt.y / 2)

    def __str__(self):      # "[(x1, y1), (x2, y2)]"
        return '[' + str(self.pt1) + ', ' + str(self.pt2) + ']'

    def __repr__(self):     # "Rectangle(x1, y1, x2, y2)"
        return 'Rectangle(' + str(self.pt1.x) + ', ' + str(self.pt1.y) + ', ' + str(self.pt2.x) + ', ' + str(self.pt2.y)  + ')'

    def __eq__(self, other):   # obsługa rect1 == rect2
        if isinstance(other, Rectangle):
            if self.pt1.x == other.pt1.x and self.pt1.y == other.pt1.y:
                return self.pt2.x == other.pt2.x and self.pt2.y == other.pt2.y
        return False

    def __ne__(self, other):        # obsługa rect1 != rect2
        return not self == other

    def area(self):            # pole powierzchni
        horizontal = self.pt2.x - self.pt1.x
        vertical = self.pt2.y - self.pt1.y
        return abs(horizontal * vertical)

    def move(self, x, y):      # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y

    def intersection(self, other): # część wspólna prostokątów
        if not isinstance(other, Rectangle):
            raise ValueError("Argument musi być prostokątem!")
        if (self.pt2.x < other.pt1.x or other.pt2.x < self.pt1.x
                or self.pt2.y < other.pt1.y or other.pt2.y < self.pt1.y):
            return None
        return Rectangle(max(self.pt1.x, other.pt1.x), max(self.pt1.y, other.pt1.y),
                         min(self.pt2.x, other.pt2.x), min(self.pt2.y, other.pt2.y))

    def cover(self, other): # prostokąt nakrywający oba
        if not isinstance(other, Rectangle):
            raise ValueError("Argument musi być prostokątem!")
        return Rectangle(min(self.pt1.x, other.pt1.x), min(self.pt1.y, other.pt1.y),
                         max(self.pt2.x, other.pt2.x), max(self.pt2.y, other.pt2.y))

    def make4(self): # zwraca krotkę czterech mniejszych
        center_pt = self.center
        rec_A = Rectangle(self.pt1.x , center_pt.y , center_pt.x , self.pt2.y)
        rec_B = Rectangle(center_pt.x , center_pt.y , self.pt2.x , self.pt2.y)
        rec_C = Rectangle(center_pt.x , self.pt1.y , self.pt2.x , center_pt.y)
        rec_D = Rectangle(self.pt1.x , self.pt1.y , center_pt.x , center_pt.y)
        return rec_A, rec_B, rec_C, rec_D

        # A-------B   po podziale  A---+---B
        # |       |                |   |   |
        # |       |                +---+---+
        # |       |                |   |   |
        # D-------C                D---+---C
