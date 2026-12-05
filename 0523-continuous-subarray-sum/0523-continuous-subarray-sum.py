class Solution:
    def checkSubarraySum(self, n: list[int], k: int) -> bool:
        d={0:-1}
        s=0
        for p in range(len(n)):
            s+=n[p]
            re=s%k
            if re in d:
                if (p-d[re]>=2):
                    return True 

            else:
                d[re]=p
        return False
