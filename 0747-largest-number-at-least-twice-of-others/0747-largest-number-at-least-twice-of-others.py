class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        maxno=max(nums)
        pos=nums.index(maxno)
        nums.remove(maxno)
        smax=max(nums)
        if maxno>=2*smax:
            return pos
        else:
            return -1