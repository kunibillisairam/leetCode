class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        re=[]
        l=[["."]*n for p in range(n)]
        r,c,pos,neg=set(),set(),set(),set()
        def bt(i):
            if (i==n):
                re.append(["".join(p) for p in l])
                return 
            for j in range(n):
                if i in r or j in c or i+j in pos or i-j in neg:
                    continue 
                l[i][j]="Q"
                r.add(i)
                c.add(j)
                pos.add(i+j)
                neg.add(i-j)
                bt(i+1)

                l[i][j]="."
                r.remove(i)
                c.remove(j)
                pos.remove(i+j)
                neg.remove(i-j)
        bt(0)
        return re

        