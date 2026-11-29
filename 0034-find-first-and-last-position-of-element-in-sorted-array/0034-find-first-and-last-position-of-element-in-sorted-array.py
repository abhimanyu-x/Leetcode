from bisect import bisect_left
from bisect import bisect_right
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        a=bisect_left(nums,target)
        if a==len(nums) or nums[a]!=target:
            return [-1,-1]
        b=bisect_right(nums,target)-1

        return [a,b]