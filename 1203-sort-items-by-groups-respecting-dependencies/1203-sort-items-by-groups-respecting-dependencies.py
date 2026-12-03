from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Step 1: Give each ungrouped item (-1) its own unique group ID
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # Step 2: Build adjacency lists and in-degree counts for both graphs
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                # Item-level dependency
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group-level dependency (only between distinct groups)
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper: Kahn's algorithm for topological sorting
        def topo_sort(graph: dict[int, list[int]], indegree: list[int], total_nodes: int) -> list[int]:
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == total_nodes else []

        # Step 3: Sort both items and groups topologically
        item_order = topo_sort(item_graph, item_indegree, n)
        group_order = topo_sort(group_graph, group_indegree, group_id)

        if not item_order or not group_order:
            return []

        # Step 4: Group the sorted items, then assemble by sorted group order
        ordered_items_by_group = defaultdict(list)
        for item in item_order:
            ordered_items_by_group[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(ordered_items_by_group[grp])

        return result
        