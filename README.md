# Max Profit Finder

Mini project, CS314 Divide and Conquer.
Finds the best day to buy and the best day to sell a stock (buy before sell) using a
divide-and-conquer maximum subarray algorithm, and compares it with a linear scan.

## Idea
Profit of buying on day i and selling on day j is `prices[j] - prices[i]`.
Take the daily changes `d[k] = prices[k+1] - prices[k]`. The best trade is the
**maximum subarray** of `d`.

Divide and conquer: split `d` in the middle. The best subarray is either entirely in the
left half, entirely in the right half, or crosses the middle.

## Complexity
- Divide & conquer: T(n) = 2T(n/2) + O(n) -> **O(n log n)** (Master Theorem, case 2)
- Linear scan (track the minimum price so far): **O(n)**
- Brute force (all pairs, only used in tests): O(n²)

## Files
- `max_profit.py` – the three algorithms + a CLI that reads a CSV
- `make_data.py` – generates a sample `prices.csv` (random walk, 250 trading days)
- `test_max_profit.py` – unit tests (includes 300 random cases checked against brute force)
- `benchmark.py` – timing for n = 1,000 to 200,000, saves `benchmark.png`

## Run
```
pip install pandas matplotlib
python make_data.py
python max_profit.py prices.csv
python -m unittest -v
python benchmark.py
```
CSV format: columns `date,close`. You can use a real price file instead of the generated one.

## Results
On the sample data both algorithms agree: buy 2024-02-16 at 94.72, sell 2024-11-19 at 182.12, profit 87.40.

| n | D&C (s) | Linear (s) |
|---|---------|-----------|
| 1,000 | 0.0018 | 0.0001 |
| 10,000 | 0.0200 | 0.0007 |
| 100,000 | 0.1560 | 0.0048 |
| 200,000 | 0.3164 | 0.0099 |

## Conclusion
Both give the same answer. The linear scan is faster and simpler, so it is the better choice
in practice. The divide-and-conquer version is still useful because the same "left / right /
crossing" idea works on problems where a simple scan is not obvious.

## Reflection
(Write your own: what surprised you, what you would do next.)
