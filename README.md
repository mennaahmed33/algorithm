# Island Counter

Mini project, CS314 graph section.
Counts separate islands in a grid of land (1) and water (0), and reports the size of the largest island (extension).

## Problem
Given a grid of 0s and 1s, count the groups of land cells connected horizontally or vertically.

```
1 1 0 0 0
1 1 0 0 0
0 0 1 0 0
0 0 0 1 1      ->  3 islands (sizes 4, 1, 2), largest = 4
```

## Method
Treat every land cell as a vertex, with edges to its 4 neighbours (diagonals do not count).
Islands are the **connected components** of this graph.
1. Read the grid and create a `visited` matrix.
2. Scan every cell. For each unvisited land cell, start a traversal.
3. The traversal (DFS or BFS flood fill) marks every land cell it reaches.
4. The number of traversals started = number of islands. The number of cells each traversal visits = island size.

Implementation notes:
- Cells are marked visited **when pushed**, so no cell is added twice.
- DFS uses an **explicit stack**, not recursion, so a 1000x1000 all-land grid does not crash (Python's recursion limit would).
- A BFS version (queue) is included. Both always give the same answer (tested on 200 random grids).

## Complexity
Grid with R rows and C columns, V = R x C cells.
- Every cell is pushed at most once and checks 4 neighbours: **O(V) = O(R x C)** time.
- `visited` matrix and stack/queue: **O(V)** extra space.

## Files
- `islands.py` – algorithm (DFS + BFS), file reader, CLI
- `test_islands.py` – 8 unit tests (slide example, empty grid, no land, all land, diagonals, single row/column, DFS = BFS, 1000x1000 grid)
- `benchmark.py` – timing on random grids up to 1200 x 1200, saves `benchmark.png`
- `grid.txt` – the slide example

## Run
```
python islands.py grid.txt
python -m unittest -v
pip install matplotlib && python benchmark.py
```

## Experiment
Random grids with about 55% land:

| Grid | Cells | DFS (s) | BFS (s) |
|------|-------|---------|---------|
| 100x100 | 10,000 | 0.003 | 0.003 |
| 400x400 | 160,000 | 0.075 | 0.068 |
| 800x800 | 640,000 | 0.256 | 0.212 |
| 1200x1200 | 1,440,000 | 0.473 | 0.489 |

Time grows roughly linearly with the number of cells, matching O(R x C). DFS and BFS are about the same speed.

## Conclusion
Counting islands is counting connected components, and one pass with a visited matrix is enough.
Using an explicit stack avoids deep recursion on big grids.

## Reflection
(Write your own: what surprised you, what you would do next.)
