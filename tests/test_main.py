from unittest import TestCase
from src.calculator.main import add
from src.calculator.main import mul
from src.calculator.main import main


class MainTestCase(TestCase):
    def test_add(self):
        self.assertEqual(5, add(2, 3))

    def test_mul(self):
        self.assertEqual(6, mul(2, 3))

    def test_main(self):
        self.assertEqual(e.exception.code, 1)
        self.assertIn(
            "a and b is required",
            captured_output
        )