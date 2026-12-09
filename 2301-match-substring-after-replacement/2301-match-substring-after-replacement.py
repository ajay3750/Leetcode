class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = [[False] * 128 for _ in range(128)]
        for i in range(128):
            allowed[i][i] = True
        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True
            
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if not allowed[ord(sub[j])][ord(s[i + j])]:
                    match = False
                    break
            if match:
                return True
        return False