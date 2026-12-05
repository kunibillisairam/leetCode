class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def bt(i,curr):
            if (len(nums) ==i):
                res.append(curr[:])
                return 
            curr.append(nums[i])
            bt(i+1,curr)
            curr.pop()
            bt(i+1,curr)
        bt(0,[])
        return res