class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        from collections import deque
        V = len(adj)

        if V == 1:
            return [0]

        degree = [len(neighbors) for neighbors in adj]

        q = deque()

        for i, d in enumerate(degree):
            if d == 1:
                q.append(i)

        total_nodes = V

        while total_nodes > 2:
            sz = len(q)
            total_nodes -= sz

            for _ in range(sz):
                v = q.popleft()

                for nei in adj[v]:
                    degree[nei] -= 1

                    if degree[nei] == 1:
                        q.append(nei)

        return list(q)