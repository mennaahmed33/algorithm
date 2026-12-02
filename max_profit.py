"""Max Profit Finder: best day to buy and sell a stock.

Idea: profit of buying on day i and selling on day j = prices[j] - prices[i].
Let diff[k] = prices[k+1] - prices[k]. Then the best profit equals the
maximum subarray sum of diff, and the subarray's ends give the buy/sell days.
"""
import sys


def _max_crossing(d, lo, mid, hi):
    """Best subarray that crosses the middle. Returns (sum, left, right)."""
    left_sum, best_left, s = float("-inf"), mid, 0
    for i in range(mid, lo - 1, -1):
        s += d[i]
        if s > left_sum:
            left_sum, best_left = s, i
    right_sum, best_right, s = float("-inf"), mid + 1, 0
    for j in range(mid + 1, hi + 1):
        s += d[j]
        if s > right_sum:
            right_sum, best_right = s, j
    return left_sum + right_sum, best_left, best_right


def _max_subarray(d, lo, hi):
    if lo == hi:
        return d[lo], lo, lo
    mid = (lo + hi) // 2
    left = _max_subarray(d, lo, mid)
    right = _max_subarray(d, mid + 1, hi)
    cross = _max_crossing(d, lo, mid, hi)
    return max(left, right, cross, key=lambda t: t[0])


def best_trade_dc(prices):
    """Divide and conquer, O(n log n). Returns (buy_day, sell_day, profit)."""
    if len(prices) < 2:
        return 0, 0, 0
    d = [prices[i + 1] - prices[i] for i in range(len(prices) - 1)]
    total, i, j = _max_subarray(d, 0, len(d) - 1)
    if total <= 0:
        return 0, 0, 0          # never profitable: don't trade
    return i, j + 1, total


def best_trade_linear(prices):
    """Single linear scan, O(n). Returns (buy_day, sell_day, profit)."""
    if len(prices) < 2:
        return 0, 0, 0
    min_day, best = 0, (0, 0, 0)
    for day in range(1, len(prices)):
        if prices[day] - prices[min_day] > best[2]:
            best = (min_day, day, prices[day] - prices[min_day])
        if prices[day] < prices[min_day]:
            min_day = day
    return best


def best_trade_brute(prices):
    """Try every pair, O(n^2). Used only to check the other two."""
    best = (0, 0, 0)
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            if prices[j] - prices[i] > best[2]:
                best = (i, j, prices[j] - prices[i])
    return best


if __name__ == "__main__":
    import pandas as pd
    path = sys.argv[1] if len(sys.argv) > 1 else "prices.csv"
    df = pd.read_csv(path)
    prices = df["close"].tolist()
    for name, fn in [("Divide & conquer", best_trade_dc), ("Linear scan", best_trade_linear)]:
        b, s, p = fn(prices)
        print(f"{name}: buy {df['date'][b]} at {prices[b]:.2f}, "
              f"sell {df['date'][s]} at {prices[s]:.2f}, profit {p:.2f}")
