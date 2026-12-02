from math import pi
from points import Point


class Circle:
    """Klasa reprezentująca okręgi na płaszczyźnie."""

    def __init__(self, x, y, radius):
        if radius < 0:
            raise ValueError("promień ujemny")
        self.pt = Point(x, y)
        self.radius = radius

    def __repr__(self):  # "Circle(x, y, radius)"
        return f"Circle({self.pt.x}, {self.pt.y}, {self.radius})"

    def __eq__(self, other):
        return self.pt == other.pt and self.radius == other.radius

    def __ne__(self, other):
        return not self == other

    def area(self):  # pole powierzchni
        return pi * self.radius ** 2

    def move(self, x, y):  # przesunięcie o (x, y)
        self.pt = Point(self.pt.x + x, self.pt.y + y)

    def cover(self, other):  # najmniejszy okrąg pokrywający oba
        v = other.pt - self.pt  # wektor od środka self do środka other
        d = v.length()  # odległość między środkami

        # Jeden okrąg leży całkowicie w drugim.
        if d + other.radius <= self.radius:
            return Circle(self.pt.x, self.pt.y, self.radius)
        if d + self.radius <= other.radius:
            return Circle(other.pt.x, other.pt.y, other.radius)

        # Średnica nowego okręgu to odcinek od "lewego końca" jednego
        # okręgu do "prawego końca" drugiego.
        radius = (d + self.radius + other.radius) / 2
        shift = radius - self.radius  # o ile przesunąć środek od self w stronę other
        x = self.pt.x + v.x * shift / d
        y = self.pt.y + v.y * shift / d
        return Circle(x, y, radius)


import unittest


class TestCircle(unittest.TestCase):
    def test_init(self):
        with self.assertRaises(ValueError):
            Circle(0, 0, -1)

    def test_repr(self):
        self.assertEqual(repr(Circle(1, 2, 3)), "Circle(1, 2, 3)")

    def test_eq_ne(self):
        self.assertTrue(Circle(1, 2, 3) == Circle(1, 2, 3))
        self.assertFalse(Circle(1, 2, 3) == Circle(1, 2, 4))
        self.assertTrue(Circle(1, 2, 3) != Circle(0, 2, 3))

    def test_area(self):
        self.assertAlmostEqual(Circle(0, 0, 2).area(), 4 * pi)
        self.assertEqual(Circle(0, 0, 0).area(), 0)

    def test_move(self):
        c = Circle(1, 1, 2)
        c.move(2, -3)
        self.assertEqual(c, Circle(3, -2, 2))

    def test_cover(self):
        # dwa równe okręgi obok siebie
        self.assertEqual(Circle(0, 0, 1).cover(Circle(4, 0, 1)), Circle(2, 0, 3))
        # jeden w drugim
        self.assertEqual(Circle(0, 0, 5).cover(Circle(1, 0, 1)), Circle(0, 0, 5))
        self.assertEqual(Circle(1, 0, 1).cover(Circle(0, 0, 5)), Circle(0, 0, 5))
        # te same okręgi
        self.assertEqual(Circle(0, 0, 2).cover(Circle(0, 0, 2)), Circle(0, 0, 2))


if __name__ == "__main__":
    unittest.main()
