"""Day 1. Run python practice.py after replacing each raise with your solution."""

import unittest


def repeats(values):
    """Return True if a number occurs twice or more. Hint: keep a set."""
    raise NotImplementedError


def same_letters(a, b):
    """Are the two lowercase words rearrangements? Count every occurrence."""
    raise NotImplementedError


def pair(values, target):
    """Return two distinct indices in increasing order or None if impossible."""
    raise NotImplementedError


def shared(a, b):
    """Return a set of numbers common to both lists."""
    raise NotImplementedError


class DayOne(unittest.TestCase):
    def test_repeats(self):
        self.assertTrue(repeats([7, 2, 7]))
        self.assertFalse(repeats([]))
        self.assertFalse(repeats([0, -1]))

    def test_letters(self):
        self.assertTrue(same_letters("listen", "silent"))
        self.assertFalse(same_letters("abb", "aab"))
        self.assertTrue(same_letters("", ""))

    def test_pair(self):
        self.assertEqual(pair([3, 3], 6), (0, 1))
        self.assertIsNone(pair([3], 6))
        self.assertEqual(pair([-4, 8, 2], -2), (0, 2))

    def test_shared(self):
        self.assertEqual(shared([2, 2, 1], [2, 3]), {2})
        self.assertEqual(shared([], [1]), set())


if __name__ == "__main__":
    unittest.main()
