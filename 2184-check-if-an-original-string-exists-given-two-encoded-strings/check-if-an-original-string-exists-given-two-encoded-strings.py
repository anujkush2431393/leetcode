from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def expand_numbers(s: str, idx: int) -> list[tuple[int, int]]:
            """Return (value, next_idx) for all ways to parse a digit run starting at idx."""
            res = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                k += 1
                res.append((val, k))
            # To cover all partitions of consecutive digits (e.g., "123" -> 1+23, 12+3, 123),
            # collect all sums of non-empty partitions of s[idx:k].
            digits = s[idx:k]
            m = len(digits)
            sums = {int(digits)}
            for mask in range(1, 1 << (m - 1)):
                total = 0
                cur = 0
                for p in range(m):
                    cur = cur * 10 + int(digits[p])
                    if (mask >> p) & 1:
                        total += cur
                        cur = 0
                total += cur
                sums.add(total)
            return [(total, k) for total in sums]

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Both strings consumed: valid iff no unmatched wildcard debt remains
            if i == n1 and j == n2:
                return diff == 0

            # If s1 has a wildcard surplus (diff > 0), s2 must consume characters/digits
            if i < n1 and s1[i].isdigit():
                for val, ni in expand_numbers(s1, i):
                    if dfs(ni, j, diff + val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for val, nj in expand_numbers(s2, j):
                    if dfs(i, nj, diff - val):
                        return True
                return False

            # Neither pointer is on a digit now
            if diff > 0:
                if j == n2:
                    return False
                return dfs(i, j + 1, diff - 1)

            if diff < 0:
                if i == n1:
                    return False
                return dfs(i + 1, j, diff + 1)

            # diff == 0: both must have a matching letter at i and j
            if i == n1 or j == n2 or s1[i] != s2[j]:
                return False
            return dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)