from collections import deque
from typing import List

class Solution:
    def sortItems(
        self,
        n: int,
        m: int,
        group: List[int],
        beforeItems: List[List[int]]
    ) -> List[int]:
        # Give each ungrouped item its own group.
        group_id = m
        for item in range(n):
            if group[item] == -1:
                group[item] = group_id
                group_id += 1

        group_count = group_id

        group_graph = [[] for _ in range(group_count)]
        group_indegree = [0] * group_count
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        for item in range(n):
            for before in beforeItems[item]:
                if group[before] == group[item]:
                    item_graph[before].append(item)
                    item_indegree[item] += 1
                else:
                    group_graph[group[before]].append(group[item])
                    group_indegree[group[item]] += 1

        def topo_sort(graph, indegree):
            queue = deque(
                node for node, degree in enumerate(indegree)
                if degree == 0
            )
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order if len(order) == len(graph) else []

        group_order = topo_sort(group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(item_graph, item_indegree)
        if not item_order:
            return []

        items_by_group = [[] for _ in range(group_count)]
        for item in item_order:
            items_by_group[group[item]].append(item)

        return [
            item
            for group in group_order
            for item in items_by_group[group]
        ]