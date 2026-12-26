class Solution:
    def maxSubstrings(self, word: str) -> int:
        first_pos = {}
        ans = 0

        for i, ch in enumerate(word):
            if ch in first_pos:
                if i - first_pos[ch] >= 3:
                    ans += 1
                    first_pos.clear()
            else:
                first_pos[ch] = i

        return ans