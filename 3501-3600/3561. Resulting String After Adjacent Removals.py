from collections import deque

class Solution:
    def resultingString(self, s: str) -> str:
        def consecutive(a: str, b: str) -> bool:
            diff = abs(ord(a) - ord(b))
            return diff == 1 or diff == 25

        n = len(s)
        if n == 0:
            return ""

        prv = [i - 1 for i in range(n)]
        nxt = [i + 1 if i + 1 < n else -1 for i in range(n)]
        removed = [False] * n
        q = deque()

        for i in range(n - 1):
            if consecutive(s[i], s[i + 1]):
                q.append(i)

        while q:
            i = q.popleft()
            if i == -1:
                continue
            j = nxt[i]
            if j == -1:
                continue
            if removed[i] or removed[j]:
                continue

            removed[i] = True
            removed[j] = True
            left = prv[i]
            right = nxt[j]
            if left != -1:
                nxt[left] = right
            if right != -1:
                prv[right] = left

            if left != -1 and right != -1 and consecutive(s[left], s[right]):
                q.append(left)

        return "".join(s[i] for i in range(n) if not removed[i])
