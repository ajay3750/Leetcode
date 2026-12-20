class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0
        
        stack = []
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                res -= nums[mid] * left * right
            stack.append(i)
            
        stack = []
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                res += nums[mid] * left * right
            stack.append(i)
            
        return res