class Solution:
    def waysToReachTarget(self, target: int, types: list[list[int]]) -> int:
        MOD = 10**9 + 7
        dp = [0] * (target + 1)
        dp[0] = 1
        for count, marks in types:
            new = [0] * (target + 1)
            for j in range(target + 1):
                if dp[j]:
                    for k in range(count + 1):
                        s = j + k * marks
                        if s > target:
                            break
                        new[s] = (new[s] + dp[j]) % MOD
            dp = new
        return dp[target]