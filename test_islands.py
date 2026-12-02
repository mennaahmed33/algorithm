import random
import unittest
from islands import count_islands, largest_island, analyze, read_grid

SLIDE = [[1, 1, 0, 0, 0],
         [1, 1, 0, 0, 0],
         [0, 0, 1, 0, 0],
         [0, 0, 0, 1, 1]]


class TestIslands(unittest.TestCase):
    def test_slide_example(self):
        self.assertEqual(count_islands(SLIDE), 3)
        self.assertEqual(largest_island(SLIDE), 4)
        self.assertEqual(sorted(analyze(SLIDE)[1]), [1, 2, 4])

    def test_read_file(self):
        self.assertEqual(read_grid("grid.txt"), SLIDE)

    def test_empty_and_no_land(self):
        self.assertEqual(count_islands([]), 0)
        self.assertEqual(count_islands([[0, 0], [0, 0]]), 0)
        self.assertEqual(largest_island([[0, 0]]), 0)

    def test_all_land(self):
        g = [[1] * 4 for _ in range(3)]
        self.assertEqual(count_islands(g), 1)
        self.assertEqual(largest_island(g), 12)

    def test_diagonal_cells_are_not_connected(self):
        self.assertEqual(count_islands([[1, 0], [0, 1]]), 2)

    def test_single_row_and_column(self):
        self.assertEqual(count_islands([[1, 0, 1, 1, 0, 1]]), 3)
        self.assertEqual(count_islands([[1], [0], [1]]), 2)

    def test_dfs_and_bfs_agree(self):
        random.seed(3)
        for _ in range(200):
            r, c = random.randint(1, 12), random.randint(1, 12)
            g = [[random.randint(0, 1) for _ in range(c)] for _ in range(r)]
            self.assertEqual(analyze(g, "dfs")[0], analyze(g, "bfs")[0])
            self.assertEqual(sorted(analyze(g, "dfs")[1]), sorted(analyze(g, "bfs")[1]))

    def test_big_grid_no_recursion_error(self):
        g = [[1] * 1000 for _ in range(1000)]
        self.assertEqual(count_islands(g), 1)
        self.assertEqual(largest_island(g), 1_000_000)


if __name__ == "__main__":
    unittest.main()
