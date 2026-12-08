class Solution:
    def findJudge(self, n: int, t: list[list[int]]) -> int:
        d=[0]*(n+1)
        for p,q in t:
            d[p]-=1
            d[q]+=1
        for i in range(1,len(d)):
            if d[i]==n-1:
                return i
        return -1
