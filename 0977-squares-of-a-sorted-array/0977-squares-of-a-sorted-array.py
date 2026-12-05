class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        k=[] 
        for i in nums:
            k.append(i**2)
        
        return sorted(k)