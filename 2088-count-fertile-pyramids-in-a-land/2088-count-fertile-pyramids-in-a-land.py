class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        dp = [[0] * n for _ in range(m)]
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m and c - 1 >= 0 and c + 1 < n:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                    else:
                        dp[r][c] = 1
                    if dp[r][c] > 1:
                        ans += dp[r][c] - 1

        inv = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r - 1 >= 0 and c - 1 >= 0 and c + 1 < n:
                        inv[r][c] = 1 + min(inv[r - 1][c - 1], inv[r - 1][c], inv[r - 1][c + 1])
                    else:
                        inv[r][c] = 1
                    if inv[r][c] > 1:
                        ans += inv[r][c] - 1

        return ans