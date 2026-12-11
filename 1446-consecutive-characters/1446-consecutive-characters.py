from itertools import groupby
class Solution:
    def maxPower(self, s: str) -> int:
        k=[]
        for x,y in groupby(s):
            k.append("".join(y))
        
        return len(max(k,key=len))