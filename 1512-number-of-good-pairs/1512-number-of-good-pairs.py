from math import factorial
class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        mp={}
        for i in range(len(nums)):
            if nums[i] not in mp:
                mp[nums[i]]=[]
            mp[nums[i]].append(i)
        
        x={}
        for i in mp:
            if len(mp[i])>=2:
                x[i]=mp[i]
        
        c=0
        for i in x:
            n=len(x[i])
            c+=factorial(n)//((factorial(n-2))*2)
        
        return c