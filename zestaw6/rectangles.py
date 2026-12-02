from points import Point


class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        self.pt1 = Point(x1, y1)  # lewy dolny
        self.pt2 = Point(x2, y2)  # prawy górny

    def __str__(self):  # "[(x1, y1), (x2, y2)]"
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):  # "Rectangle(x1, y1, x2, y2)"
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):  # obsługa rect1 == rect2
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):  # obsługa rect1 != rect2
        return not self == other

    def center(self):  # zwraca środek prostokąta (Point)
        return Point((self.pt1.x + self.pt2.x) / 2, (self.pt1.y + self.pt2.y) / 2)

    def area(self):  # pole powierzchni (liczba)
        width = self.pt2.x - self.pt1.x
        height = self.pt2.y - self.pt1.y
        return width * height

    def move(self, x, y):  # przesunięcie o (x, y)
        self.pt1 = Point(self.pt1.x + x, self.pt1.y + y)
        self.pt2 = Point(self.pt2.x + x, self.pt2.y + y)


# Kod testujący moduł.
import unittest


class TestRectangle(unittest.TestCase):
    def setUp(self):
        self.rect = Rectangle(0, 0, 4, 2)

    def test_str(self):
        self.assertEqual(str(self.rect), "[(0, 0), (4, 2)]")

    def test_repr(self):
        self.assertEqual(repr(self.rect), "Rectangle(0, 0, 4, 2)")

    def test_eq(self):
        self.assertTrue(self.rect == Rectangle(0, 0, 4, 2))
        self.assertFalse(self.rect == Rectangle(0, 0, 5, 2))

    def test_ne(self):
        self.assertTrue(self.rect != Rectangle(1, 1, 4, 2))
        self.assertFalse(self.rect != Rectangle(0, 0, 4, 2))

    def test_center(self):
        self.assertEqual(self.rect.center(), Point(2, 1))
        self.assertEqual(Rectangle(-2, -2, 2, 2).center(), Point(0, 0))

    def test_area(self):
        self.assertEqual(self.rect.area(), 8)
        self.assertEqual(Rectangle(1, 1, 1, 5).area(), 0)

    def test_move(self):
        self.rect.move(1, 3)
        self.assertEqual(self.rect, Rectangle(1, 3, 5, 5))
        self.rect.move(-1, -3)
        self.assertEqual(self.rect, Rectangle(0, 0, 4, 2))


if __name__ == "__main__":
    unittest.main()
