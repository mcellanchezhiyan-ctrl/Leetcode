class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == "0":
            return 0

        ways_prev2 = 1  # dp[i - 2] (empty string base case)
        ways_prev1 = 1  # dp[i - 1] (first char s[0] is non-zero)

        for i in range(1, len(s)):
            curr = 0

            # Single-digit decode: '1' through '9'
            if s[i] != "0":
                curr += ways_prev1

            # Two-digit decode: "10" through "26"
            two_digit = int(s[i - 1 : i + 1])
            if 10 <= two_digit <= 26:
                curr += ways_prev2

            ways_prev2 = ways_prev1
            ways_prev1 = curr

        return ways_prev1