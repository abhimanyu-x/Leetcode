class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        k=max(candies)
        a=[]
        for i in candies:
            if i+extraCandies>=k:
                a.append(True)
            else:
                a.append(False)
        
        return a