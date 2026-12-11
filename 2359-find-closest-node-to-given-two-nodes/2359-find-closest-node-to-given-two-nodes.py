class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)

        def distances(start):
            dist = [-1] * n
            d = 0
            while start != -1 and dist[start] == -1:
                dist[start] = d
                d += 1
                start = edges[start]
            return dist

        d1 = distances(node1)
        d2 = distances(node2)

        ans, best = -1, float('inf')
        for i in range(n):
            if d1[i] != -1 and d2[i] != -1:
                m = max(d1[i], d2[i])
                if m < best:
                    best, ans = m, i
        return ans