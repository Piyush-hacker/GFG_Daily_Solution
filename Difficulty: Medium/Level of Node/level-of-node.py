class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        def dfs(cur=0,prv=None):
            nonlocal adj,x
            if cur==x:
                return 0
            ret=float('inf')
            for nxt in adj[cur]:
                if nxt==prv:
                    continue
                ret=min(ret,dfs(nxt,cur)+1)
            return ret
        ret=dfs()
        return ret if ret!=float('inf') else -1