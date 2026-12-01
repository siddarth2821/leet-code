from typing import List

class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        children = [[] for _ in range(n)]

        for node in range(1, n):
            children[parent[node]].append(node)

        new_parent = parent[:]
        ancestors = [[] for _ in range(26)]

        # Iterative DFS with enter/exit events, preserving ancestor state
        # separately for each character.
        stack = [(0, False)]
        while stack:
            node, exiting = stack.pop()
            char = ord(s[node]) - ord('a')

            if exiting:
                ancestors[char].pop()
                continue

            if node != 0 and ancestors[char]:
                new_parent[node] = ancestors[char][-1]

            ancestors[char].append(node)
            stack.append((node, True))
            for child in reversed(children[node]):
                stack.append((child, False))

        # Build the final tree and accumulate subtree sizes bottom-up.
        new_children = [[] for _ in range(n)]
        for node in range(1, n):
            new_children[new_parent[node]].append(node)

        order = [0]
        for node in order:
            order.extend(new_children[node])

        answer = [1] * n
        for node in reversed(order[1:]):
            answer[new_parent[node]] += answer[node]

        return answer