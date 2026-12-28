class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = cur = reach = 0
        for i in range(n):
            cur += diff[i]
            if cur <= 0 and i >= reach:
                ans += 1
                reach = min(n, i + 3)
        return ans