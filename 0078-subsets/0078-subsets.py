from itertools import combinations
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        k=[]
        for i in range(len(nums)+1):
            k.extend(list(combinations(nums,i)))
        
        return k