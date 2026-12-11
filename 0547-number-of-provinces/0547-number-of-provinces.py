class Solution:
    def findCircleNum(self, c: List[List[int]]) -> int:
        n=len(c)
        parent=[p for p in range(n)]
        count=n

        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        def union(i,j):
            nonlocal count
            i=find(i)
            j=find(j)
            if(i!=j):
                parent[i]=j
                count=count-1
        for i in range(n):
            for j in range(i+1,n):
                if (c[i][j]==1):
                    union(i,j)
        return count

        