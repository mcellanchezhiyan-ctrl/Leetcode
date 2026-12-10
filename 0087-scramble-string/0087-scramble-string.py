from collections import Counter
from functools import lru_cache


class Solution:
    @lru_cache(None)
    def isScramble(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True
        if len(s1) != len(s2) or Counter(s1) != Counter(s2):
            return False

        n = len(s1)
        for i in range(1, n):
            # Case 1: Not swapped
            if self.isScramble(s1[:i], s2[:i]) and self.isScramble(s1[i:], s2[i:]):
                return True
            # Case 2: Swapped
            if self.isScramble(s1[:i], s2[n - i :]) and self.isScramble(s1[i:], s2[: n - i]):
                return True

        return False