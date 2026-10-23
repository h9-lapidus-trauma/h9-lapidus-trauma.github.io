"""golgi imports, with nothing of its own to offer yet."""
import unittest

import golgi


class Import(unittest.TestCase):

    def test_imported_with_its_version(self):
        self.assertIsInstance(golgi.__version__, str)
        self.assertEqual(golgi.__all__, [])


if __name__ == '__main__':
    unittest.main()
