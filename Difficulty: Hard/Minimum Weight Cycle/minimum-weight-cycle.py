import sys
from heapq import heappush, heappop

class Solution:
    def dijkstra(self, adj, src, bu, bv):
        dist = [float("inf")] * len(adj)
        dist[src] = 0
        heap = [(0, src)]

        while heap:
            d, node = heappop(heap)
            if d > dist[node]:
                continue
            for nxt, wt in adj[node]:
                # skip the removed edge (both directions)
                if (node == bu and nxt == bv) or (node == bv and nxt == bu):
                    continue
                if dist[nxt] > d + wt:
                    dist[nxt] = d + wt
                    heappush(heap, (dist[nxt], nxt))
        return dist

    def findMinCycle(self, adj):
        ans = float("inf")
        for u in range(len(adj)):
            for v, w in adj[u]:
                if u < v:  # each undirected edge only once
                    d = self.dijkstra(adj, u, u, v)[v]
                    if d != float("inf"):
                        ans = min(ans, d + w)
        return ans if ans != float("inf") else -1

