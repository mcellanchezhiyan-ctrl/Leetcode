from math import gcd
from typing import List


class Solution:

  def subsequencePairCount(self, nums: List[int]) -> int:
    MOD = 10**9 + 7
    max_val = max(nums)

    # dp[g1][g2] = number of disjoint non-empty subsequence pairs (seq1, seq2)
    # considered so far with gcd(seq1) == g1 and gcd(seq2) == g2
    # (0 represents an empty subsequence)
    dp = [[0] * (max_val + 1) for _ in range(max_val + 1)]
    dp[0][0] = 1

    for x in nums:
      # Copy current state since we decide whether to place x into seq1, seq2, or neither
      nxt = [row[:] for row in dp]

      for g1 in range(max_val + 1):
        ng1 = x if g1 == 0 else gcd(g1, x)
        for g2 in range(max_val + 1):
          ways = dp[g1][g2]
          if ways == 0:
            continue

          # Option 1: append x to seq1
          nxt[ng1][g2] = (nxt[ng1][g2] + ways) % MOD

          # Option 2: append x to seq2
          ng2 = x if g2 == 0 else gcd(g2, x)
          nxt[g1][ng2] = (nxt[g1][ng2] + ways) % MOD

      dp = nxt

    # Sum over all equal non-empty GCDs g from 1 to max_val
    ans = 0
    for g in range(1, max_val + 1):
      ans = (ans + dp[g][g]) % MOD

    return ans