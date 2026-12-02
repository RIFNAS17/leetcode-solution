from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def unite(a, b):
            a = find(a)
            b = find(b)
            if a != b:
                parent[a] = b
        for a, b in pairs:
            unite(a, b)
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        result = list(s)
        for indexes in groups.values():
            chars = []
            for i in indexes:
                chars.append(s[i])
            chars.sort()
            indexes.sort()
            for i in range(len(indexes)):
                result[indexes[i]] = chars[i]
        return "".join(result)