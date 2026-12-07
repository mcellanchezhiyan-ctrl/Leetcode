class Solution:

    def longestRepeating(
        self, s: str, queryCharacters: str, queryIndices: list[int]
    ) -> list[int]:
        n = len(s)
        chars = list(s)

        # Each node stores: (left_char, right_char, pref_len, suff_len, best_len)
        size = 1
        while size < n:
            size <<= 1

        # Default neutral state for empty/padding leaves
        neutral = ("", "", 0, 0, 0)
        tree = [neutral] * (2 * size)
        seg_len = [0] * (2 * size)

        for i in range(size):
            idx = size + i
            seg_len[idx] = 1
            if i < n:
                ch = chars[i]
                tree[idx] = (ch, ch, 1, 1, 1)

        for i in range(size - 1, 0, -1):
            seg_len[i] = seg_len[2 * i] + seg_len[2 * i + 1]
            tree[i] = self._merge(
                tree[2 * i], tree[2 * i + 1], seg_len[2 * i], seg_len[2 * i + 1]
            )

        ans: list[int] = []
        for ch, pos in zip(queryCharacters, queryIndices):
            chars[pos] = ch
            node = size + pos
            tree[node] = (ch, ch, 1, 1, 1)
            node >>= 1
            while node >= 1:
                tree[node] = self._merge(
                    tree[2 * node],
                    tree[2 * node + 1],
                    seg_len[2 * node],
                    seg_len[2 * node + 1],
                )
                node >>= 1
            ans.append(tree[1][4])

        return ans

    def _merge(
        self,
        left: tuple[str, str, int, int, int],
        right: tuple[str, str, int, int, int],
        len_l: int,
        len_r: int,
    ) -> tuple[str, str, int, int, int]:
        l_ch, r_ch_l, pref_l, suff_l, best_l = left
        l_ch_r, r_ch, pref_r, suff_r, best_r = right

        if not l_ch:
            return right
        if not l_ch_r:
            return left

        best = best_l if best_l >= best_r else best_r
        pref = pref_l
        suff = suff_r

        if r_ch_l == l_ch_r:
            bridge = suff_l + pref_r
            if bridge > best:
                best = bridge
            if pref_l == len_l:
                pref = len_l + pref_r
            if suff_r == len_r:
                suff = len_r + suff_l

        return (l_ch, r_ch, pref, suff, best)