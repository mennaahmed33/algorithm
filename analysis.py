import random, time, csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def insertion_sort(arr):
    a = arr[:]
    comparisons = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comparisons, shifts

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    l, r = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            out.append(l[i]); i += 1
        else:
            out.append(r[j]); j += 1
    return out + l[i:] + r[j:]

def make_input(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    return random.sample(range(n * 10), n)

def timeit(fn, data, runs=3):
    best = float("inf")
    for _ in range(runs):
        t = time.perf_counter()
        fn(data)
        best = min(best, time.perf_counter() - t)
    return best

sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
kinds = ["sorted", "reverse", "random"]
rows = []

for kind in kinds:
    for n in sizes:
        data = make_input(kind, n)
        _, comps, shifts = insertion_sort(data)
        t_ins = timeit(lambda d: insertion_sort(d), data)
        t_mrg = timeit(merge_sort, data)
        rows.append([kind, n, comps, shifts, t_ins, t_mrg])
        print(f"{kind:8} n={n:5} comps={comps:9} shifts={shifts:9} ins={t_ins:.5f}s merge={t_mrg:.5f}s")

with open("results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["input", "n", "comparisons", "shifts", "insertion_time_s", "merge_time_s"])
    w.writerows(rows)

# Plot 1: insertion sort time per input type
plt.figure(figsize=(8, 5))
for kind in kinds:
    pts = [(r[1], r[4]) for r in rows if r[0] == kind]
    plt.plot(*zip(*pts), marker="o", label=kind)
plt.xlabel("n"); plt.ylabel("time (s)")
plt.title("Insertion sort running time"); plt.legend(); plt.grid(True)
plt.savefig("insertion_times.png", dpi=150); plt.close()

# Plot 2: random input vs merge sort
plt.figure(figsize=(8, 5))
rnd = [r for r in rows if r[0] == "random"]
plt.plot([r[1] for r in rnd], [r[4] for r in rnd], marker="o", label="Insertion sort")
plt.plot([r[1] for r in rnd], [r[5] for r in rnd], marker="s", label="Merge sort")
plt.xlabel("n"); plt.ylabel("time (s)")
plt.title("Insertion vs Merge sort (random input)"); plt.legend(); plt.grid(True)
plt.savefig("insertion_vs_merge.png", dpi=150); plt.close()
