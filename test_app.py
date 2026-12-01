import unittest

from app import calculate_duty


class TestCalculateDuty(unittest.TestCase):
    def test_group_1(self):
        
        self.assertAlmostEqual(calculate_duty(1000, "1"), 50.00)

    def test_group_2(self):
        
        self.assertAlmostEqual(calculate_duty(1000, "2"), 100.00)

    def test_group_3(self):
        
        self.assertAlmostEqual(calculate_duty(1000, "3"), 150.00)

    def test_different_amount(self):
        
        self.assertAlmostEqual(calculate_duty(2000, "2"), 200.00)

    def test_zero_amount(self):
        for group in ("1", "2", "3"):
            with self.subTest(group=group):
                self.assertEqual(calculate_duty(0, group), 0)

    def test_negative_amount(self):
        
        for group in ("1", "2", "3"):
            for amount in (-0.01, -100):
                with self.subTest(group=group, amount=amount):
                    with self.assertRaises(ValueError):
                        calculate_duty(amount, group)

    def test_small_positive_amount(self):
        self.assertAlmostEqual(calculate_duty(0.20, "1"), 0.01)

    def test_fractional_amount(self):
        self.assertAlmostEqual(calculate_duty(123.45, "2"), 12.35)

    def test_unknown_group(self):
        with self.assertRaises(ValueError):
            calculate_duty(1000, "4")

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            calculate_duty("abc", "1")


if __name__ == "__main__":
    unittest.main()