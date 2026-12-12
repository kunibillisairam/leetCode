class Solution:
    def carFleet(self, ta: int, p: list[int], s: list[int]) -> int:
        r=[]
        for i in range(len(p)):
            t= (ta-p[i])/s[i]
            r.append((p[i],t))
        r.sort(reverse=True)
        st=[]

        for p,t in r:
            if( not st or t>st[-1]  ):
                st.append(t)
        return len(st)            