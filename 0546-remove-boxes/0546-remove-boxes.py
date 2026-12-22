from functools import cache

class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        @cache
        def dp(l: int, r: int, k: int) -> int:
            if l > r:
                return 0

            # Group consecutive boxes matching boxes[l]
            while l < r and boxes[l + 1] == boxes[l]:
                l += 1
                k += 1

            # Option 1: remove the current streak of (k + 1) boxes
            best = (k + 1) * (k + 1) + dp(l + 1, r, 0)

            # Option 2: remove the middle segment [l+1, m-1] to merge boxes[m]
            for m in range(l + 1, r + 1):
                if boxes[m] == boxes[l]:
                    candidate = dp(l + 1, m - 1, 0) + dp(m, r, k + 1)
                    if candidate > best:
                        best = candidate

            return best

        return dp(0, len(boxes) - 1, 0)