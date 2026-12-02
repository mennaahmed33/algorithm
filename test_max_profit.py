import random
import unittest
from max_profit import best_trade_dc, best_trade_linear, best_trade_brute


class TestMaxProfit(unittest.TestCase):
    def test_example(self):
        self.assertEqual(best_trade_dc([7, 1, 5, 3, 6, 4]), (1, 4, 5))
        self.assertEqual(best_trade_linear([7, 1, 5, 3, 6, 4]), (1, 4, 5))

    def test_decreasing_prices_no_trade(self):
        self.assertEqual(best_trade_dc([5, 4, 3, 2, 1])[2], 0)
        self.assertEqual(best_trade_linear([5, 4, 3, 2, 1])[2], 0)

    def test_single_and_empty(self):
        self.assertEqual(best_trade_dc([5])[2], 0)
        self.assertEqual(best_trade_linear([])[2], 0)

    def test_increasing(self):
        self.assertEqual(best_trade_dc([1, 2, 3, 4])[2], 3)

    def test_random_against_brute_force(self):
        random.seed(1)
        for _ in range(300):
            p = [random.randint(1, 100) for _ in range(random.randint(2, 40))]
            expected = best_trade_brute(p)[2]
            self.assertEqual(best_trade_dc(p)[2], expected)
            self.assertEqual(best_trade_linear(p)[2], expected)


if __name__ == "__main__":
    unittest.main()
