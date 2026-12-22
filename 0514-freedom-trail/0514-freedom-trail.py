from collections import defaultdict
from functools import cache

class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        pos = defaultdict(list)
        for i, ch in enumerate(ring):
            pos[ch].append(i)

        @cache
        def dfs(key_idx: int, ring_idx: int) -> int:
            if key_idx == len(key):
                return 0

            target = key[key_idx]
            best = float("inf")

            for nxt in pos[target]:
                diff = abs(ring_idx - nxt)
                rotate_cost = min(diff, n - diff)
                total_cost = rotate_cost + 1 + dfs(key_idx + 1, nxt)
                if total_cost < best:
                    best = total_cost

            return best

        return dfs(0, 0)