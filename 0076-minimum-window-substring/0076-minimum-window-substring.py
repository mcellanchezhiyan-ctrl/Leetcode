from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)
        window: dict[str, int] = {}

        required = len(need)
        formed = 0

        left = 0
        best_len = float("inf")
        best_range = (0, 0)

        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1

            if ch in need and window[ch] == need[ch]:
                formed += 1

            while formed == required and left <= right:
                curr_len = right - left + 1
                if curr_len < best_len:
                    best_len = curr_len
                    best_range = (left, right)

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1

                left += 1

        if best_len == float("inf"):
            return ""

        start, end = best_range
        return s[start : end + 1]