from typing import List

class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        # Preprocess connected components as contiguous segments
        comp = [0] * n
        current_comp = 0
        
        for i in range(1, n):
            if nums[i] - nums[i - 1] > maxDiff:
                current_comp += 1
            comp[i] = current_comp
            
        # Answer each query in O(1) time
        return [comp[u] == comp[v] for u, v in queries]