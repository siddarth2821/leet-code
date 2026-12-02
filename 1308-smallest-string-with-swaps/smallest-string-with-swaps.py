from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            parent[find(a)] = find(b)

        for a, b in pairs:
            union(a, b)

        indices_by_root = defaultdict(list)
        for i in range(len(s)):
            indices_by_root[find(i)].append(i)

        result = list(s)
        for indices in indices_by_root.values():
            chars = sorted(s[i] for i in indices)
            for i, char in zip(indices, chars):
                result[i] = char

        return "".join(result)