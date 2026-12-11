
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        if m > n:
            return False

        without = 0
        with_change = 0

        for ch in t:
            if with_change < m and s[with_change] == ch:
                with_change += 1

            with_change = max(with_change, without + 1)

            if without < m and s[without] == ch:
                without += 1

            if with_change == m:
                return True

        return False
