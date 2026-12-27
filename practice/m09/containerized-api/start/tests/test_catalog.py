import unittest

from toolshed.__main__ import read_catalog


class CatalogTests(unittest.TestCase):
    def test_every_tool_has_a_copy(self):
        self.assertTrue(all(copies > 0 for copies in read_catalog().values()))


if __name__ == "__main__":
    unittest.main()
