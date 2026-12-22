from collections import deque

class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        def clean(s: str) -> str:
            stack = []
            for ch in s:
                if stack and stack[-1][0] != ch and stack[-1][1] >= 3:
                    stack.pop()
                if stack and stack[-1][0] == ch:
                    stack[-1][1] += 1
                else:
                    stack.append([ch, 1])
            if stack and stack[-1][1] >= 3:
                stack.pop()
            return "".join(ch * cnt for ch, cnt in stack)

        start_hand = "".join(sorted(hand))
        queue = deque([(board, start_hand, 0)])
        visited = {(board, start_hand)}

        while queue:
            curr_board, curr_hand, step = queue.popleft()

            for i in range(len(curr_board) + 1):
                for j in range(len(curr_hand)):
                    # Skip duplicate balls in hand
                    if j > 0 and curr_hand[j] == curr_hand[j - 1]:
                        continue
                    # Skip inserting right after the same color (redundant)
                    if i > 0 and curr_board[i - 1] == curr_hand[j]:
                        continue

                    # Only insert if it matches the next ball or splits two identical balls
                    pick = False
                    if i < len(curr_board) and curr_board[i] == curr_hand[j]:
                        pick = True
                    elif (
                        0 < i < len(curr_board)
                        and curr_board[i - 1] == curr_board[i]
                        and curr_board[i] != curr_hand[j]
                    ):
                        pick = True

                    if pick:
                        new_board = clean(
                            curr_board[:i] + curr_hand[j] + curr_board[i:]
                        )
                        if not new_board:
                            return step + 1

                        new_hand = curr_hand[:j] + curr_hand[j + 1:]
                        if (new_board, new_hand) not in visited:
                            visited.add((new_board, new_hand))
                            queue.append((new_board, new_hand, step + 1))

        return -1
        