import math


class Solution:

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(num: int) -> int:
            return (
                (num // a)
                + (num // b)
                + (num // c)
                - (num // ab)
                - (num // bc)
                - (num // ac)
                + (num // abc)
            )

        left, right = 1, 2 * 10**9
        while left < right:
            mid = left + (right - left) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left