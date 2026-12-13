class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        stack = [] 
        total = 0

        for i in range(n + 1):
            cur = arr[i] if i < n else 0  
            while stack and arr[stack[-1]] >= cur:
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                total += arr[mid] * left * right
            stack.append(i)

        return total % MOD