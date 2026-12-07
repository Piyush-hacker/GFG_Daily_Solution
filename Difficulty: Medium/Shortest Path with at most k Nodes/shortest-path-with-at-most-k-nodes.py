from collections import deque

class Solution:
    def findCheapestCost(self, V, edges, src, dst, k):

        adj = [[] for _ in range(V)]

        for u, v, wt in edges:
            adj[u].append((v, wt))

        dist = [float('inf')] * V
        dist[src] = 0

        q = deque()
        q.append(src)

        stops = 0

        while q and stops <= k:

            size = len(q)
            temp = dist.copy()

            for _ in range(size):
                u = q.popleft()

                for v, wt in adj[u]:
                    if dist[u] + wt < temp[v]:
                        temp[v] = dist[u] + wt
                        q.append(v)

            dist = temp
            stops += 1

        return dist[dst] if dist[dst] != float('inf') else -1

