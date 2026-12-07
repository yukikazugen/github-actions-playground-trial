from unittest import TestCase

from src.calculator.main import add
from src.calculator.main import mul


class MainTestCase(TestCase):
    def test_add(self):
            self.assertEqual(5, add(2, 3))

    def test_mul(self):
            self.assertEqual(6, mul(2, 3))
