class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        k=[]
        for i in range(len(nums)):
            c=0
            for j in range(len(nums)):
                if nums[j]<nums[i]:
                    c+=1
            k.append(c)

        return k