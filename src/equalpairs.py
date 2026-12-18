class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows = {}
        count = 0
        cols = len(grid[0])

        # Build rows dict
        for row in grid:
            t = tuple(row)
            rows[t] = rows.get(t, 0) + 1

        # Iterate over the columns and check if in set
        for i in range(cols):
            col = tuple([row[i] for row in grid])
            count += rows.get(col, 0)

        return count


if __name__ == "__main__":
    Solution().equalPairs(
        [[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]
    )
