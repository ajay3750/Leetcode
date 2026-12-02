class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        graph = [[] for _ in range(n)]
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)
        component = [-1] * n
        for start in range(n):
            if component[start] != -1:
                continue

            component[start] = start
            stack = [start]
            while stack:
                index = stack.pop()
                for neighbor in graph[index]:
                    if component[neighbor] == -1:
                        component[neighbor] = start
                        stack.append(neighbor)
        positions = [[] for _ in range(n)]
        buckets = [[] for _ in range(26)]
        for index, char in enumerate(s):
            group = component[index]
            positions[group].append(index)
            buckets[ord(char) - ord('a')].append(group)
        result = list(s)
        next_slot = [0] * n
        for letter, groups in enumerate(buckets):
            char = chr(ord('a') + letter)
            for group in groups:
                index = positions[group][next_slot[group]]
                result[index] = char
                next_slot[group] += 1

        return ''.join(result)