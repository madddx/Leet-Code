class Solution:
    def appealSum(self, s: str) -> int:
        n, last, ans = len(s), {}, 0
        for i, c in enumerate(s):
            starts = i - last.get(c, -1)
            ends = n - i
            ans += starts * ends
            last[c] = i

        return ans
