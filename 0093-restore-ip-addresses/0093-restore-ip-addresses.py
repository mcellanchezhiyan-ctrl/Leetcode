class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        result: list[str] = []

        def backtrack(start: int, parts: list[str]) -> None:
            if len(parts) == 4:
                if start == n:
                    result.append(".".join(parts))
                return

            # Remaining characters must fit in the remaining (4 - len(parts)) segments
            remaining_parts = 4 - len(parts)
            rem_chars = n - start
            if rem_chars < remaining_parts or rem_chars > remaining_parts * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break

                seg = s[start : start + length]

                # Reject leading zeros for multi-digit segments
                if len(seg) > 1 and seg[0] == "0":
                    break

                if int(seg) <= 255:
                    parts.append(seg)
                    backtrack(start + length, parts)
                    parts.pop()
                else:
                    break

        backtrack(0, [])
        return result