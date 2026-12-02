import random, time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from max_profit import best_trade_dc, best_trade_linear

random.seed(0)
sizes = [1_000, 5_000, 10_000, 50_000, 100_000, 200_000]
t_dc, t_lin = [], []
for n in sizes:
    p = [random.uniform(50, 150) for _ in range(n)]
    for fn, out in [(best_trade_dc, t_dc), (best_trade_linear, t_lin)]:
        best = float("inf")
        for _ in range(3):
            t = time.perf_counter(); fn(p); best = min(best, time.perf_counter() - t)
        out.append(best)
    print(f"n={n:7} D&C={t_dc[-1]:.4f}s linear={t_lin[-1]:.4f}s")

plt.plot(sizes, t_dc, marker="o", label="Divide & conquer  O(n log n)")
plt.plot(sizes, t_lin, marker="s", label="Linear scan  O(n)")
plt.xlabel("n (days)"); plt.ylabel("time (s)")
plt.title("Max profit: D&C vs linear scan"); plt.legend(); plt.grid(True)
plt.savefig("benchmark.png", dpi=150)
