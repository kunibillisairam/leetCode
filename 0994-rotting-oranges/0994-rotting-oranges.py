class Solution:
    def orangesRotting(self, g: list[list[int]]) -> int:
        t=0
        nof=0
        r=len(g)
        c=len(g[0])
        q=[]
        for i in range(len(g)):
            for j in range(len(g[0])):
                if g[i][j]== 1:
                    nof+=1
                elif g[i][j]==2:
                    q.append((i,j))
        d=[(-1,0),(1,0),(0,-1),(0,1)]
        while (q and nof>0):
            for p in range(len(q)):
                i,j=q.pop(0)
                for di,dj in d:
                    ni=i+di
                    nj=j+dj
                    if (0<=ni<r and 0<=nj<c):
                        if(g[ni][nj] ==1):
                            nof-=1
                            g[ni][nj]=2
                            q.append((ni,nj))
            t+=1
        if nof==0 :
            return t
        return -1

        

                
