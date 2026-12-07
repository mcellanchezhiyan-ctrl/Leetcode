class Solution:

    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == "H":
                # Case 1: Can place a bucket to the right (feeds i and possibly i + 2)
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    # Skip i, the bucket at i + 1, and hamster i + 2 (already fed)
                    i += 3
                    continue
                # Case 2: Otherwise must place a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    buckets += 1
                # Case 3: No empty spot on either side
                else:
                    return -1
            i += 1

        return buckets