from itertools import combinations
class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        k=list(combinations(arr,3))
        x=0
        for i in k:
            if abs(i[0]-i[1])<=a and abs(i[1]-i[2])<=b and abs(i[0]-i[2])<=c:
                x+=1
        
        return x