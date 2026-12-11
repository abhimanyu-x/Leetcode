class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        mp={}
        for i in arr:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        for i in mp:
            if mp[i]*4>len(arr):
                return i