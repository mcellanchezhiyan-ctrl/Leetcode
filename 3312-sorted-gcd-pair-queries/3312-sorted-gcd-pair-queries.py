from bisect import bisect_right
from typing import List


class Solution:

  def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
    max_val = max(nums)

    # 1. Frequency of each number in nums
    freq = [0] * (max_val + 1)
    for x in nums:
      freq[x] += 1

    # 2. count_mult[d] = number of elements in nums divisible by d
    count_mult = [0] * (max_val + 1)
    for d in range(1, max_val + 1):
      for m in range(d, max_val + 1, d):
        count_mult[d] += freq[m]

    # 3. pairs_mult[d] = total pairs (i, j) with i < j where both nums[i] and nums[j] are multiples of d
    #    Note: any pair sharing a common multiple d has gcd(nums[i], nums[j]) a multiple of d
    pairs_mult = [0] * (max_val + 1)
    for d in range(1, max_val + 1):
      c = count_mult[d]
      if c >= 2:
        pairs_mult[d] = c * (c - 1) // 2

    # 4. exact_gcd[g] = number of pairs (i, j) with i < j whose exact gcd is g
    #    Iterate g from max_val down to 1 so multiples have already been computed
    exact_gcd = [0] * (max_val + 1)
    for g in range(max_val, 0, -1):
      total_with_g_factor = pairs_mult[g]
      for m in range(2 * g, max_val + 1, g):
        total_with_g_factor -= exact_gcd[m]
      exact_gcd[g] = total_with_g_factor

    # 5. Build prefix sums over exact_gcd[1..max_val] to represent sorted gcdPairs
    #    A value g occupies indices [prefix[g-1], prefix[g] - 1] in sorted gcdPairs
    prefix = [0] * (max_val + 1)
    for g in range(1, max_val + 1):
      prefix[g] = prefix[g - 1] + exact_gcd[g]

    # 6. Answer each query via binary search on cumulative pair counts
    ans = []
    for q in queries:
      # Smallest g with prefix[g] > q corresponds to index q in sorted gcdPairs
      g = bisect_right(prefix, q, 1, max_val + 1)
      ans.append(g)

    return ans