from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    C = 10**5
    s = sorted(nums)
    max1, max2, max3 = s[-1], s[-2], s[-3]
    min1, min2 = s[0], s[1]

    best_three = max(max1 * max2 * max3, max1 * min1 * min2)
    best_pair_pos = max(max1 * max2, min1 * min2) * C
    best_pair_neg = -(max1 * min1) * C

    return max(best_three, best_pair_pos, best_pair_neg)