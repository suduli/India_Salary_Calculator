import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import Salary  # noqa: E402


class AnnualizationTest(unittest.TestCase):
    """Monthly input x12 and the same annual input must give the same CTC (issue #1)."""

    def test_basic_is_annualized_once(self):
        # 50,000 a month = 600,000 a year; CTC = 2 x annual basic.
        self.assertAlmostEqual(Salary.calculate_annual_salary_based_on_basic(50_000 * 12), 1_200_000)
        self.assertAlmostEqual(Salary.calculate_annual_salary_based_on_basic(600_000), 1_200_000)

    def test_every_component_agrees_for_the_same_basic(self):
        annual_basic = 600_000
        expected = annual_basic * Salary.BASIC_MULTIPLIER
        cases = [
            (Salary.calculate_annual_salary_based_on_basic, annual_basic),
            (Salary.calculate_annual_salary_based_on_pf, annual_basic * Salary.PF_MULTIPLIER),
            (Salary.calculate_annual_salary_based_on_hra, annual_basic * Salary.HRA_MULTIPLIER),
            (Salary.calculate_annual_salary_based_on_gratuity, annual_basic * Salary.GRATUITY_MULTIPLIER),
        ]
        for fn, annual_component in cases:
            with self.subTest(fn=fn.__name__):
                self.assertAlmostEqual(fn(annual_component), expected, places=6)


class ParseAmountTest(unittest.TestCase):
    def test_accepts_positive_numbers(self):
        self.assertEqual(Salary.parse_amount("50000"), 50000.0)
        self.assertEqual(Salary.parse_amount("0"), 0.0)

    def test_rejects_bad_input(self):
        for text in ["-1", "nan", "inf", "abc", ""]:
            with self.subTest(text=text):
                self.assertIsNone(Salary.parse_amount(text))


if __name__ == "__main__":
    unittest.main()
