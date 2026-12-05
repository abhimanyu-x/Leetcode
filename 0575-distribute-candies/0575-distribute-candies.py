class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        c=candyType
        x=set(c)
        if len(x)>=len(c)//2:
            return len(c)//2
        else:
            return len(x)