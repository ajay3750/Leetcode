class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
                
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
                
        ans = min(n, max(left) + 1)
        
        for i in range(1, n - 1):
            if (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                l = 1
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l = left[i - 1]
                r = 1
                if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
                    r = right[i + 1]
                ans = max(ans, l + 1 + r)
                
        return ans