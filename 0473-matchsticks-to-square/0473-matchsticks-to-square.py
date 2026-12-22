class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if len(matchsticks) < 4 or total % 4 != 0:
            return False

        target = total // 4
        matchsticks.sort(reverse=True)

        if matchsticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(idx: int) -> bool:
            if idx == len(matchsticks):
                return all(side == target for side in sides)

            stick = matchsticks[idx]
            for i in range(4):
                # Skip if adding this stick exceeds target side length
                if sides[i] + stick > target:
                    continue
                # Prune identical side lengths already tried at this step
                if i > 0 and sides[i] == sides[i - 1]:
                    continue

                sides[i] += stick
                if backtrack(idx + 1):
                    return True
                sides[i] -= stick

                # If placing in an empty side fails, other empty sides will also fail
                if sides[i] == 0:
                    break

            return False

        return backtrack(0)