from typing import List

MOD = 10**9 + 7


class Solution:
    def assignEdgeWeights(
        self, edges: List[List[int]], queries: List[List[int]]
    ) -> List[int]:
        n = len(edges) + 1
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        LOG = max(1, n.bit_length())
        up = [[0] * (n + 1) for _ in range(LOG)]
        depth = [0] * (n + 1)

        # Iterative DFS/BFS from root 1
        stack = [1]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v != up[0][u]:
                    up[0][v] = u
                    depth[v] = depth[u] + 1
                    stack.append(v)

        for k in range(1, LOG):
            up_k = up[k]
            up_prev = up[k - 1]
            for u in range(1, n + 1):
                p = up_prev[u]
                if p:
                    up_k[u] = up_prev[p]

        def lca(u: int, v: int) -> int:
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            for k in range(LOG):
                if (diff >> k) & 1:
                    u = up[k][u]
            if u == v:
                return u
            for k in range(LOG - 1, -1, -1):
                if up[k][u] != up[k][v]:
                    u = up[k][u]
                    v = up[k][v]
            return up[0][u]

        pow2 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow2[i] = (pow2[i - 1] * 2) % MOD

        ans = []
        for u, v in queries:
            if u == v:
                ans.append(0)
                continue
            w = lca(u, v)
            edges_cnt = depth[u] + depth[v] - 2 * depth[w]
            ans.append(pow2[edges_cnt - 1])

        return ans