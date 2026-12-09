class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        mp={}
        for i in nums:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        mp=dict(sorted(mp.items(),key=lambda x: x[1],reverse=True))
        return list(mp.keys())[:k]
