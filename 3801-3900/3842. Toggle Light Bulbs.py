class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()
        for i in bulbs:
            res ^= {i}
        return sorted(res)
      
