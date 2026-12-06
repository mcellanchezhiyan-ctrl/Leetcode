from typing import List


class Solution:

  def arrayRankTransform(self, arr: List[int]) -> List[int]:
    if not arr:
      return []

    # Sort unique elements in ascending order
    sorted_unique = sorted(set(arr))

    # Map each unique element to its 1-based rank
    rank_map = {val: idx + 1 for idx, val in enumerate(sorted_unique)}

    # Replace each element in the original array with its rank
    return [rank_map[x] for x in arr]