class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for a, b in invocations:
            graph[a].append(b)

        sus = [False] * n
        sus[k] = True
        q = deque([k])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if not sus[v]:
                    sus[v] = True
                    q.append(v)

        for a, b in invocations:
            if not sus[a] and sus[b]:
                return list(range(n))

        return [i for i in range(n) if not sus[i]]