
class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        cur = 0

        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            total += cur
            last[ch] = i

        return total
