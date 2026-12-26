
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        s = set()

        for x in bulbs:
            if x in s:
                s.remove(x)
            else:
                s.add(x)

        return sorted(s)
