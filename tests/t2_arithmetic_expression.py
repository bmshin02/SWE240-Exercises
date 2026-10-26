"""Run from the project folder with: python3 -B -m unittest -v tests.t2_arithmetic_expression"""

import unittest

from evaluate import Evaluate


class TestEvaluate(unittest.TestCase):
    def setUp(self):
        self.evaluator = Evaluate()

    def assert_expressions(self, cases):
        for expression, expected in cases:
            with self.subTest(expression=expression):
                self.assertAlmostEqual(self.evaluator.solve_exp(expression), expected)

    def test_single_numbers(self):
        self.assert_expressions((("42", 42), ("0", 0), ("1234", 1234)))

    def test_basic_operations(self):
        self.assert_expressions((
            ("2+3", 5), ("7-3", 4), ("3-7", -4),
            ("4*3", 12), ("8/2", 4), ("3/2", 1.5),
        ))

    def test_multiple_digit_numbers(self):
        self.assert_expressions((("12+34", 46), ("100-25*2", 50)))

    def test_spaces(self):
        self.assertEqual(self.evaluator.tokenize(" 12 + 3 "), ["12", "+", "3"])
        self.assertEqual(self.evaluator.solve_exp(" 12 + 3 * 2 "), 18)
        self.assertEqual(self.evaluator.solve_exp("10\t+ 20 * 2"), 50)

    def test_operator_precedence(self):
        self.assert_expressions((
            ("2+3*4", 14), ("8/2+3", 7),
            ("10-6/2", 7), ("2*3+4*5", 26),
        ))

    def test_equal_precedence_runs_left_to_right(self):
        self.assert_expressions((
            ("8-3-2", 3), ("8/2*3", 12),
            ("24/4/2", 3), ("10-3+2", 9),
        ))

    def test_signed_numbers(self):
        self.assert_expressions((
            ("-1+2*3", 5), ("-42", -42), ("+42", 42),
            ("2*-3", -6), ("6/-2", -3),
            ("3--2", 5), ("3+-2", 1),
        ))

    def test_zero_operands(self):
        self.assert_expressions((("0+5", 5), ("5*0", 0), ("0/5", 0)))

    def test_fractional_results(self):
        self.assert_expressions((("1/3+1/3", 2 / 3), ("5/2*3", 7.5)))

    def test_division_by_zero(self):
        for expression in ("8/0", "1+8/0", "0/0"):
            with self.subTest(expression=expression):
                with self.assertRaises(ZeroDivisionError):
                    self.evaluator.solve_exp(expression)

    def test_invalid_expressions(self):
        cases = (
            "foo / 30 + 7",   # word as an operand
            "2 ^ 3",          # invalid operator
            "2 ** 3",         # two operators in a row
            "3.5 + 1",        # not an integer
            "(1 + 2)",        # parentheses are not allowed
            "1 2",            # two numbers with no operator
            "5 +",            # ends with an operator
            "* 3",            # starts with an operator
            "--2",            # two signs
            "",               # empty
            "   ",            # only spaces
        )
        for expression in cases:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    self.evaluator.solve_exp(expression)

    def test_integer_range(self):
        self.assert_expressions((
            ("2147483647", 2 ** 31 - 1), ("-2147483648", -2 ** 31),
        ))
        for expression in ("2147483648", "-2147483649", "1 + 2147483648"):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    self.evaluator.solve_exp(expression)

    def test_repeated_calls_do_not_share_state(self):
        self.assertEqual(self.evaluator.solve_exp("2+3"), 5)
        self.assertEqual(self.evaluator.solve_exp("4*5"), 20)

    def test_is_operator(self):
        for ch in "+-*/":
            with self.subTest(character=ch):
                self.assertTrue(self.evaluator.is_operator(ch))
        for ch in ("1", "a", " "):
            with self.subTest(character=ch):
                self.assertFalse(self.evaluator.is_operator(ch))


if __name__ == "__main__":
    unittest.main(verbosity=2)
