class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float],
                     queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)
        for (a, b), v in zip(equations, values):
            graph[a][b] = v
            graph[b][a] = 1.0 / v

        def dfs(start, end, visited):
            if start not in graph or end not in graph:
                return -1.0
            if start == end:
                return 1.0
            visited.add(start)
            for nei, w in graph[start].items():
                if nei not in visited:
                    res = dfs(nei, end, visited)
                    if res != -1.0:
                        return res * w
            return -1.0

        return [dfs(a, b, set()) for a, b in queries]