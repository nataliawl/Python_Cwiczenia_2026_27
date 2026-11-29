import pytest
from points import Point
from rectangles import Rectangle

class TestRectangle:

   @classmethod
   def setup_class(self):
       self.rectangle24 = Rectangle(2, 4, 4, 8)
       self.rectangle24_clone = Rectangle(2, 4, 4, 8)
       self.rectangle46 = Rectangle(4, 6, 6, 10)
       self.rectangle510 = Rectangle(5, 10, 7, 12)
       self.square3 = Rectangle(3, 3, 6, 6)
       self.points = [Point(2, 4), Point(4, 8)]
       self.points2 = (Point(2, 4), Point(4, 8))
       self.pom_int = 3

   def test_init(self):
       pytest.raises(ValueError, lambda: Rectangle(4, 8 , 2, 4))
       pytest.raises(ValueError, lambda: Rectangle( 4, 4, 8, 4))

   def test_str(self):
       assert str(self.rectangle24) == "[(2, 4), (4, 8)]"

   def test_repr(self):
       assert repr(self.rectangle24) == "Rectangle(2, 4, 4, 8)"

   def test_eq(self):
       assert (self.rectangle24 == self.rectangle24_clone) == True
       assert (self.rectangle24 == self.square3) == False
       assert (self.rectangle24 == self.pom_int) == False

   def test_ne(self):
       assert (self.rectangle24 != self.rectangle24_clone) == False
       assert (self.rectangle24 != self.square3) == True
       assert (self.rectangle24 != self.pom_int) == True

   def test_area(self):
       assert self.rectangle24.area() == 8
       assert self.square3.area() == 9

   def test_move(self):
       move_rec = Rectangle(2, 4, 4, 8)
       move_rec.move(2,2)
       assert move_rec == self.rectangle46

   def test_intersection(self):
       pytest.raises(ValueError, self.rectangle24.intersection, self.pom_int)
       assert (self.rectangle24.intersection(self.square3) == Rectangle(3, 4, 4, 6))
       assert self.rectangle24.intersection(self.rectangle510) is None

   def test_cover(self):
       pytest.raises(ValueError, self.rectangle24.cover, self.pom_int)
       assert self.rectangle24.cover(self.square3) == Rectangle(2, 3, 6, 8)

   def test_make4(self):
       rec_A, rec_B, rec_C, rec_D = self.rectangle24.make4()
       assert rec_A == Rectangle(2, 6, 3, 8)
       assert rec_B == Rectangle(3, 6, 4, 8)
       assert rec_C == Rectangle(3, 4, 4, 6)
       assert rec_D == Rectangle(2, 4, 3, 6)

   def test_from_points(self):
       assert Rectangle.from_points(self.points) == self.rectangle24
       assert Rectangle.from_points(self.points2) == self.rectangle24

   def test_properties(self):
       assert self.rectangle24.pt1.x == self.rectangle24.left
       assert self.rectangle24.pt1.y == self.rectangle24.bottom
       assert self.rectangle24.pt2.x == self.rectangle24.right
       assert self.rectangle24.pt2.y == self.rectangle24.top
       assert self.rectangle24.height == 4
       assert self.rectangle24.width == 2
       assert self.rectangle24.center == Point(3, 6)
