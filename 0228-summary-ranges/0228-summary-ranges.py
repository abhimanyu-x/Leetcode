class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        x=[]
        k=[]
        for i in range(len(nums)):
            if i==len(nums)-1:
                break
            if nums[i]==nums[i+1]-1:
                x.extend([nums[i],nums[i+1]])
            elif nums[i]!=nums[i+1]-1 and len(x)>0:
                k.append(str(x[0])+"->"+str(x[-1]))
                x=[]
            elif nums[i]!=nums[i+1]-1 and len(x)==0:
                k.append(str(nums[i]))

        if len(x)==0:
            if len(nums)>0:
                k.append(str(nums[-1]))
        else:
            k.append(str(x[0])+"->"+str(nums[-1]))

        return k