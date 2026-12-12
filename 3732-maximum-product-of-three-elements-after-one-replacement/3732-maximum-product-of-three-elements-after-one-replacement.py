class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums=[abs(i) for i in nums]
        a=max(nums)
        nums.remove(a)
        b=max(nums)
        c=a*b
        return c*pow(10,5)