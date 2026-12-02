# Empirical Analysis of Insertion Sort

Mini project for *Algorithms: Analysis and Design*.

## What's inside
- `analysis.py` – insertion sort (counts comparisons and shifts), merge sort, timing experiments, plots
- `results.csv` – raw results
- `insertion_times.png` – insertion sort time on sorted / reverse / random inputs
- `insertion_vs_merge.png` – insertion sort vs merge sort on random inputs

## How to run
```
pip install matplotlib
python analysis.py
```

## Experiment
n = 100, 500, 1000, 2000, 3000, 4000, 5000 on three input types: sorted, reverse-sorted, random.
Each time is the best of 3 runs.

## Findings
- **Sorted (best case):** n-1 comparisons, 0 shifts. Time grows linearly -> O(n).
- **Reverse-sorted (worst case):** n(n-1)/2 comparisons and shifts (12,497,500 at n=5000). Time grows quadratically -> O(n²).
- **Random (average case):** about half the worst case (~6.2M comparisons at n=5000), still O(n²).
- **Vs merge sort:** merge sort stays O(n log n) whatever the input. At n=5000 on random data it took ~0.006s vs ~0.47s for insertion sort. Insertion sort only wins on already (nearly) sorted data, where it is O(n) and has very low overhead.

## Conclusion
Insertion sort is fine for small or almost-sorted inputs, but for general data merge sort scales far better.
