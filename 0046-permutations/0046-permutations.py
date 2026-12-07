class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        
        re=[]
        def bt(path):
            if (len(path)==len(nums)):
                re.append(path[:])
                return 
            for i in nums:
                if i not in path:
                    path.append(i)
                    bt(path)
                    path.pop()
        bt([])
        return re

        