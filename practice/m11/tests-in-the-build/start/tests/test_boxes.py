import unittest

from boxes import boxes


class BoxTests(unittest.TestCase):
    def test_a_full_box(self):
        self.assertEqual(boxes(6), 1)

    def test_one_more_glass_needs_another_box(self):
        self.assertEqual(boxes(7), 2)
