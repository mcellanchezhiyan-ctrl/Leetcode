from math import gcd


class Solution:

  def gcdSum(self, nums: list[int]) -> int:
    n = len(nums)
    prefix_gcd = [0] * n
    curr_max = 0

    # 1. Build prefixGcd[i] = gcd(nums[i], max(nums[0..i]))
    for i, val in enumerate(nums):
      if val > curr_max:
        curr_max = val
      prefix_gcd[i] = gcd(val, curr_max)

    # 2. Sort prefixGcd in non-decreasing order
    prefix_gcd.sort()

    # 3. Pair smallest and largest unpaired elements until indices cross
    total = 0
    left, right = 0, n - 1
    while left < right:
      total += gcd(prefix_gcd[left], prefix_gcd[right])
      left += 1
      right -= 1

    return total