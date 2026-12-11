class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        a=[]
        for i in range(1,arr[-1]):
            if i not in arr:
                a.append(i)
        
        if len(a)>=k:
            return a[k-1]
        else:
            return arr[-1]+k-len(a)