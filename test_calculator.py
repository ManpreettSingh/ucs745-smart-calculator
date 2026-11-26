"""Unit tests for Smart Calculator CLI (post-merge unified suite)."""

import re
import unittest
from calculator import add, subtract, multiply, divide, calculate, format_result


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(multiply(4, 3), 12)

    def test_divide_precision(self):
        self.assertEqual(divide(22, 7, precision=2), 3.14)

    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "Audit Alert"):
            divide(10, 0)

    def test_calculate_dispatch(self):
        self.assertEqual(calculate("+", 2, 3), 5)

    def test_format_result_precision_without_timestamp(self):
        self.assertEqual(
            format_result("+", 2, 3, 5, precision=2, include_timestamp=False),
            "[Result] 2 + 3 = 5.00",
        )

    def test_format_result_audit_timestamp(self):
        out = format_result("/", 22, 7, 3.14, precision=2, include_timestamp=True)
        self.assertRegex(out, r"^\[\d{2}:\d{2}:\d{2}\] 22 / 7 = 3\.14$")


if __name__ == "__main__":
    unittest.main()
