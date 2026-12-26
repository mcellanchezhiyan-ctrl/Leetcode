class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        # dp[(alt_sum, next_parity)] = set of possible products
        # Use limit + 1 to represent any product > limit (still reachable to become 0 if multiplied by 0)
        dp = {}
        OVER = limit + 1

        for x in nums:
            new_dp = {state: set(prods) for state, prods in dp.items()}

            # Option 1: Start a new subsequence with x (even index 0 -> next parity is 1)
            start_prod = x if x <= limit else OVER
            state0 = (x, 1)
            if state0 not in new_dp:
                new_dp[state0] = set()
            new_dp[state0].add(start_prod)

            # Option 2: Extend existing subsequences
            for (s, parity), prods in dp.items():
                if parity == 0:
                    ns, np = s + x, 1
                else:
                    ns, np = s - x, 0

                nstate = (ns, np)
                if nstate not in new_dp:
                    new_dp[nstate] = set()
                target = new_dp[nstate]

                for p in prods:
                    if x == 0 or p == 0:
                        target.add(0)
                    elif p == OVER or p * x > limit:
                        target.add(OVER)
                    else:
                        target.add(p * x)

            dp = new_dp

        ans = -1
        for parity in (0, 1):
            for p in dp.get((k, parity), ()):
                if p <= limit and p > ans:
                    ans = p

        return ans