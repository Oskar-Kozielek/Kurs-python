from random import choice


def zero_one():
    """Zwraca 0, 1, 0, 1, 0, 1, ..."""
    while True:
        yield 0
        yield 1


def random_walk():
    """Zwraca losowo "N", "E", "S" lub "W"."""
    while True:
        yield choice(("N", "E", "S", "W"))


def week_days():
    """Zwraca 0, 1, 2, 3, 4, 5, 6, 0, 1, 2, ..."""
    while True:
        for day in range(7):
            yield day


import unittest
from itertools import islice


class TestIterators(unittest.TestCase):
    def test_zero_one(self):
        self.assertEqual(list(islice(zero_one(), 6)), [0, 1, 0, 1, 0, 1])

    def test_random_walk(self):
        steps = list(islice(random_walk(), 100))
        self.assertEqual(len(steps), 100)
        for step in steps:
            self.assertIn(step, ("N", "E", "S", "W"))

    def test_week_days(self):
        self.assertEqual(list(islice(week_days(), 9)), [0, 1, 2, 3, 4, 5, 6, 0, 1])


if __name__ == "__main__":
    unittest.main()
