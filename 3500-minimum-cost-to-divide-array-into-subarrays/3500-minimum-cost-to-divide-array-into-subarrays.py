class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        p = [0] *(n + 1)
        c = [0] *(n + 1)
        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]
        
        dp = [float('inf')] * (n + 1)
        dp[n] =0
        total_c= c[n]
        for i in range(n - 1,-1, -1):
            k_cost = k * (total_c- c[i])
            for j in range(i, n):
                cur = p[j + 1]* (c[j + 1] - c[i]) + k_cost + dp[j + 1]
                if cur < dp[i]:
                    dp[i] = cur
        return dp[0]