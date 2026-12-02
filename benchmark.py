import random, time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from islands import analyze

random.seed(0)
sizes = [100, 200, 400, 800, 1200]
t_dfs, t_bfs = [], []
for n in sizes:
    g = [[1 if random.random() < 0.55 else 0 for _ in range(n)] for _ in range(n)]
    for method, out in [("dfs", t_dfs), ("bfs", t_bfs)]:
        best = float("inf")
        for _ in range(3):
            t = time.perf_counter(); analyze(g, method); best = min(best, time.perf_counter() - t)
        out.append(best)
    print(f"{n}x{n} ({n*n:8} cells): DFS={t_dfs[-1]:.3f}s BFS={t_bfs[-1]:.3f}s")

cells = [n * n for n in sizes]
plt.plot(cells, t_dfs, marker="o", label="DFS (stack)")
plt.plot(cells, t_bfs, marker="s", label="BFS (queue)")
plt.xlabel("number of cells (V)"); plt.ylabel("time (s)")
plt.title("Island counter: time grows linearly with grid size")
plt.legend(); plt.grid(True)
plt.savefig("benchmark.png", dpi=150)
