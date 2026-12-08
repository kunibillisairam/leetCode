class Solution:
    def validPath(self, n: int, ed: list[list[int]], source: int, destination: int) -> bool:
        g=[[] for p in range(n)]
        for u,v in ed:
            g[u].append(v)
            g[v].append(u)
        v=set()
        q=[source]
        v.add(source)
        while(q):
            node=q.pop()
            if node== destination:
                return True
            for p in g[node]:
                if p not in v:
                    v.add(p)
                    q.append(p)
        return False

