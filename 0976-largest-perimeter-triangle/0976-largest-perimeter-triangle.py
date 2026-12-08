class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        maxperi=0
        for i in range(len(nums)-2):
            if nums[i+1]+nums[i+2]>nums[i]:
                k=nums[i+1]+nums[i+2]+nums[i]
                if k>maxperi:
                    maxperi=k

        return maxperi