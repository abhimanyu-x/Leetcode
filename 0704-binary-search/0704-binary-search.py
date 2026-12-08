from bisect import bisect_left
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        k=bisect_left(nums,target)
        if k<len(nums) and nums[k]==target:
            return k
        else:
            return -1