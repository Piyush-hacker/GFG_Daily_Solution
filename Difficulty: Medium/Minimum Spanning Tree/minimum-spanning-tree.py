class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        ret=0
        seen=set([0])
        hp=[(w,v,) for v,w in adj[0]]
        import heapq
        heapq.heapify(hp)
        while hp:
            w,v=heapq.heappop(hp)
            if v in seen:
                continue
            seen.add(v)
            ret+=w
            for v,w in adj[v]:
                heapq.heappush(hp,(w,v,))
        return ret