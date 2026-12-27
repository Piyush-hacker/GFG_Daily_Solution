class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        sta=max(1,n-r+l-1)
        if sta>r-l:
            return [-1]
        return [*range(r,r-sta-1,-1)][::-1]+[*range(r-1,r-n+sta,-1)]