class Solution:
    def numIslands(self, g: List[List[str]]) -> int:
        r=len(g)
        c=len(g[0])
        count=0
        def dfs(i,j):
            if (i<0 or i>=r or j<0 or j>=c or g[i][j]=="0"):
                return
            g[i][j]="0"
            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)
        for i in range(r):
            for j in range(c):
                if g[i][j]=="1":
                    count+=1
                dfs(i,j)    
        return count
        