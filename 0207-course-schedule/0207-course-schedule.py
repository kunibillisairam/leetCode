class Solution:
    def canFinish(self, n: int, pre: list[list[int]]) -> bool:
        
        d=[0]*(n)
        q=[]
        if len(pre)==0:
            return True
        adj = [[] for i in range(n)]
        
        for p in range(len(pre)):
            d[pre[p][0]]+=1
            adj[pre[p][1]].append(pre[p][0])


        c=0
        for i in range(n):
            if (d[i]==0):
                q.append(i)
        while(q):
            node=q.pop(0)
            c+=1
            for p in adj[node]:
                d[p]=d[p]-1
                if(d[p]==0):
                    q.append(p)
        
        if c==n:
            return True
        
        return False