class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mask = 0
        for b in bulbs:
            mask ^= 1 << b
        return [b for b in range(1, 101) if (mask >> b) & 1]