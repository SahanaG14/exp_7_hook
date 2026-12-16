import unittest

class TestApp(unittest.TestCase):
    def test_even(self):
        self.assertEqual(4%2,0)

if __name__ == "__main__":
    unittest.main()
