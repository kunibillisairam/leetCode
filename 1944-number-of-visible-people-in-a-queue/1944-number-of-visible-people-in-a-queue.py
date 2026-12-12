class Solution:
    def canSeePersonsCount(self, h: list[int]) -> list[int]:
        n=len(h)
        res=[0]*n
        st=[]
        st.append(n-1)
        for i in range(n-2,-1,-1):
            while st and  (h[st[-1]] <h[i]):
                
                st.pop()
                res[i]+=1
            else:
                if len(st)!=0:
                    res[i]+=1
                st.append(i)
        return res