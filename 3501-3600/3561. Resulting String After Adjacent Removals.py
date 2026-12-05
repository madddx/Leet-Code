class Solution:
    # Adjacent in the alphabet: difference 1, or 25 for the 'a' and 'z' wrap
    def diff(self, a: str, b: str) -> bool:
        d = abs(ord(a) - ord(b))
        return d == 1 or d == 25

    def resultingString(self, s: str) -> str:
        res = []                        # Acts as the stack
        for ch in s:
            if res and self.diff(res[-1], ch):
                res.pop()               # Remove the pair
            else:
                res.append(ch)
        return "".join(res)
        
