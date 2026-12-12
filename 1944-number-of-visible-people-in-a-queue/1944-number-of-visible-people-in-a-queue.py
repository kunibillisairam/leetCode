class Solution:
    def canSeePersonsCount(self, h: list[int]) -> list[int]:
        n=len(h)
        res=[0]*n
        st=[]
        
        for i in range(n-1,-1,-1):
            while st and  (h[st[-1]] <h[i]):
                
                st.pop()
                res[i]+=1
        
            if st:
                res[i]+=1
            st.append(i)
        return res