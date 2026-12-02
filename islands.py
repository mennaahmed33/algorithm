"""Island Counter: count separate islands (connected groups of 1s) in a grid.

Each land cell is a vertex, neighbours (up, down, left, right) are edges,
so the number of islands = number of connected components.
"""
import sys
from collections import deque

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def read_grid(path):
    """Milestone 1: read the grid from a text file (digits, with or without spaces)."""
    grid = []
    with open(path) as f:
        for line in f:
            line = line.replace(" ", "").strip()
            if line:
                grid.append([int(c) for c in line])
    return grid


def explore_dfs(grid, visited, r, c):
    """Milestones 2-3: iterative DFS with an explicit stack. Returns the island size.

    Cells are marked visited when pushed, so no cell enters the stack twice.
    """
    rows, cols = len(grid), len(grid[0])
    stack = [(r, c)]
    visited[r][c] = True
    size = 0
    while stack:
        x, y = stack.pop()
        size += 1
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                stack.append((nx, ny))
    return size


def explore_bfs(grid, visited, r, c):
    """Same idea with a queue (BFS flood fill)."""
    rows, cols = len(grid), len(grid[0])
    queue = deque([(r, c)])
    visited[r][c] = True
    size = 0
    while queue:
        x, y = queue.popleft()
        size += 1
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                queue.append((nx, ny))
    return size


def analyze(grid, method="dfs"):
    """Returns (number_of_islands, list_of_island_sizes)."""
    if not grid or not grid[0]:
        return 0, []
    explore = explore_dfs if method == "dfs" else explore_bfs
    visited = [[False] * len(grid[0]) for _ in grid]      # Milestone 1
    sizes = []
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and not visited[r][c]:      # Milestone 2
                sizes.append(explore(grid, visited, r, c))  # Milestone 3
    return len(sizes), sizes                               # Milestone 4


def count_islands(grid, method="dfs"):
    return analyze(grid, method)[0]


def largest_island(grid, method="dfs"):
    """Extension: size of the largest island (0 if there is none)."""
    return max(analyze(grid, method)[1], default=0)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "grid.txt"
    g = read_grid(path)
    n, sizes = analyze(g)
    print(f"Islands: {n}")
    print(f"Island sizes: {sizes}")
    print(f"Largest island: {max(sizes, default=0)}")
