class Solution:
    def maxScore(self, s: str) -> int:
        k=list(s)
        maxno=0
        for i in range(len(k)-1):
            if k[0:i+1].count('0')+k[i+1::].count('1')>maxno:
                maxno=k[0:i+1].count('0')+k[i+1::].count('1')
        
        return maxno
