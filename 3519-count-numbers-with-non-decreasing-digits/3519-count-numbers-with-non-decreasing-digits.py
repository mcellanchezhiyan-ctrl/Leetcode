class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        MOD = 10**9 + 7

        def to_base(num: int) -> list[int]:
            if num == 0:
                return [0]
            digits = []
            while num > 0:
                digits.append(num % b)
                num //= b
            return digits[::-1]

        def count_upto(num: int) -> int:
            if num < 0:
                return 0
            digits = to_base(num)
            n = len(digits)

            from functools import lru_cache

            @lru_cache(None)
            def dp(pos: int, prev: int, tight: bool) -> int:
                if pos == n:
                    return 1
                limit = digits[pos] if tight else b - 1
                total = 0
                for d in range(prev, limit + 1):
                    total += dp(pos + 1, d, tight and (d == limit))
                return total % MOD

            return dp(0, 0, True)

        return (count_upto(int(r)) - count_upto(int(l) - 1)) % MOD