class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        n = len(numWays)
        ways = [1] + numWays[:]
        ans = []
        for i in range(1, n + 1):
            if ways[i] == 0:
                continue
            if ways[i] != 1:
                return []
            ans.append(i)
            for s in range(n, i - 1, -1):   # go downward
                ways[s] -= ways[s - i]
        return ans