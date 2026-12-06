from collections import defaultdict
from typing import List


class Solution:

  def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
    adj = defaultdict(list)
    for u, v in edges:
      adj[u].append(v)
      adj[v].append(u)

    visited = [False] * n
    complete_count = 0

    for start in range(n):
      if visited[start]:
        continue

      # Explore the connected component via DFS
      stack = [start]
      visited[start] = True
      nodes = []
      degree_sum = 0

      while stack:
        curr = stack.pop()
        nodes.append(curr)
        degree_sum += len(adj[curr])
        for nxt in adj[curr]:
          if not visited[nxt]:
            visited[nxt] = True
            stack.append(nxt)

      # Each internal edge in an undirected component contributes 2 to degree_sum
      m = len(nodes)
      edge_count = degree_sum // 2
      if edge_count == m * (m - 1) // 2:
        complete_count += 1

    return complete_count