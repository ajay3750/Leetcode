class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        cur = 0
        res = 0
        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            res += cur
            last[ch] = i
        return res