import unittest
from converter import Converter


class TestConverter(unittest.TestCase):
    def test_high(self):
        self.assertEqual(Converter.do(100.7), 1000)
        self.assertEqual(Converter.do(150.0), 1000)

    def test_positive(self):
        self.assertEqual(Converter.do(0.1), 0)
        self.assertEqual(Converter.do(99.9), 99)

    def test_zero(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)

    def test_negative_middle(self):
        self.assertEqual(Converter.do(-0.1), -5)
        self.assertEqual(Converter.do(-30.4), -35)

    def test_low(self):
        self.assertEqual(Converter.do(-30.5), -2000)
        self.assertEqual(Converter.do(-100.0), -2000)



    def test_160(self):
        self.assertEqual(Converter.do(160.0), 1000)

    def test_z(self):
        x = int("0.0")
        with self.assertRaises(ValueError):
            Converter.do(x)

        self.assertEqual(Converter.do(x), 0)


if __name__ == '__main__':
    unittest.main()