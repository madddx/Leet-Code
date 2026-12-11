class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        a = b = 0

        for c in t:
            # already used the replacement: need a real match
            if b < n and s[b] == c:
                b += 1

            # or use the replacement now: turn s[a] into c
            b = max(b, a + 1)

            # no replacement: need a real match
            if a < n and s[a] == c:
                a += 1

            if b >= n:
                return True

        return False
