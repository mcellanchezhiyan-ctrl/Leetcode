class Solution:

    def maximumLengthSubstring(self, s: str) -> int:
        freq: dict[str, int] = {}
        left = 0
        best = 0

        for right, ch in enumerate(s):
            freq[ch] = freq.get(ch, 0) + 1

            while freq[ch] > 2:
                left_ch = s[left]
                freq[left_ch] -= 1
                left += 1

            current_len = right - left + 1
            if current_len > best:
                best = current_len

        return best