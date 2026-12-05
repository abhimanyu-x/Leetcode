class Solution:
    def findLHS(self,nums:list[int])->int:
        nums.sort()
        l=0
        maxl=0
        for r in range(len(nums)):
            while nums[r]-nums[l]>1:
                l+=1
            if nums[r]-nums[l]==1:
                maxl=max(maxl,r-l+1)
        return maxl