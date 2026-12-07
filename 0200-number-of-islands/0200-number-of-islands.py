class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = 0
        m, n = len(grid), len(grid[0])

        def dfs(i, j):
            grid[i][j] = "0"
            for d1, d2 in dirs:
                n1, n2 = i + d1, j + d2
                if 0 <= n1 < m and 0<= n2 < n and grid[n1][n2] == "1":
                    dfs(n1, n2)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i, j)
        return res