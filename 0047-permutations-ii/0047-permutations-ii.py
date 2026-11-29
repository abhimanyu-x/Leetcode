from itertools import permutations
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        k=list(permutations(nums,len(nums)))
        a=[]
        for i in k:
            if i not in a:
                a.append(i)
        
        return a