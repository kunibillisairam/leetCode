class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        n = len(grid)
        NEG = float('-inf')
        
        dp = [[NEG] * n for _ in range(n)]
        dp[0][0] = grid[0][0]

        for k in range(1, 2 * n - 1):
            new = [[NEG] * n for _ in range(n)]
            for r1 in range(max(0, k - n + 1), min(n - 1, k) + 1):
                c1 = k - r1
                if grid[r1][c1] == -1:
                    continue
                for r2 in range(r1, min(n - 1, k) + 1):
                    c2 = k - r2
                    if grid[r2][c2] == -1:
                        continue
                    best = max(
                        dp[r1][r2],
                        dp[r1 - 1][r2] if r1 else NEG,
                        dp[r1][r2 - 1] if r2 else NEG,
                        dp[r1 - 1][r2 - 1] if r1 and r2 else NEG,
                    )
                    if best == NEG:
                        continue
                    gain = grid[r1][c1]
                    if r1 != r2:
                        gain += grid[r2][c2]
                    new[r1][r2] = best + gain
            dp = new

        return max(0, dp[n - 1][n - 1])