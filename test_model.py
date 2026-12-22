import unittest
from fractions import Fraction
from model import BASE_WEIGHTS, balanced, feasible, solve, value

class ModelTests(unittest.TestCase):
    def test_known_small_case(self):
        self.assertEqual(solve(5, BASE_WEIGHTS), (2, 1, 1, 1))
        self.assertEqual(value((2, 1, 1, 1), BASE_WEIGHTS), Fraction(33, 2))

    def test_equal_weights(self):
        self.assertEqual(solve(12, (1, 1, 1, 1)), (3, 3, 3, 3))

    def test_all_budgets_and_baseline(self):
        for budget in range(4, 25):
            a = solve(budget, BASE_WEIGHTS)
            self.assertEqual(sum(a), budget)
            self.assertTrue(all(1 <= x <= 6 for x in a))
            self.assertGreaterEqual(value(a, BASE_WEIGHTS),
                                    value(balanced(budget), BASE_WEIGHTS))

    def test_independent_greedy_check(self):
        for weights in (BASE_WEIGHTS, (2, 4, 3, 5), (1, 1, 1, 1)):
            for budget in range(4, 25):
                a = [1] * 4
                for _ in range(budget - 4):
                    candidates = [i for i in range(4) if a[i] < 6]
                    i = max(candidates, key=lambda k: (Fraction(weights[k], a[k]+1), -k))
                    a[i] += 1
                self.assertEqual(value(a, weights), value(solve(budget, weights), weights))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            solve(3, BASE_WEIGHTS)
        with self.assertRaises(ValueError):
            solve(12, (0, 1, 1, 1))

if __name__ == "__main__":
    unittest.main()
