class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        a=[]
        for i in matrix:
            a.extend(i)
        
        a.sort()
        return a[k-1]
