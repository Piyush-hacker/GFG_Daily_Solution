class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        ret=[]
        prv=0
        for cur in presum:
            ret.append(cur-prv)
            prv=cur
        return ret