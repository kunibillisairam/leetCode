class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(conversions) + 1
        adj = [[] for _ in range(n)]
        for s, t, f in conversions:
            adj[s].append((t, f))

        res = [0] * n
        res[0] = 1
        q = deque([0])
        while q:
            u = q.popleft()
            for v, f in adj[u]:
                res[v] = res[u] * f % MOD
                q.append(v)
        return res