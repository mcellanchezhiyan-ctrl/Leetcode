from collections import defaultdict
from typing import List


class Solution:

  def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
    adj = defaultdict(list)
    in_deg = defaultdict(int)
    out_deg = defaultdict(int)

    # 1. Build the directed graph and track in/out degrees
    for u, v in pairs:
      adj[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    # 2. Find the starting node for the Eulerian path:
    # A node with out_degree - in_degree == 1 (or any node if it's a circuit)
    start_node = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start_node = node
        break

    # 3. Iterative Hierholzer's algorithm to avoid recursion depth limits
    path = []
    stack = [start_node]
    while stack:
      curr = stack[-1]
      if adj[curr]:
        next_node = adj[curr].pop()
        stack.append(next_node)
      else:
        path.append(stack.pop())

    # 4. Reverse the post-order traversal and reconstruct pairs
    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]