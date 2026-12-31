from collections import deque

class Solution:
    def rotation(self, n):
        dq = deque()

        for i in range(n, 0, -1):
            dq.appendleft(i)
            dq.rotate(i % len(dq))

        return list(dq)