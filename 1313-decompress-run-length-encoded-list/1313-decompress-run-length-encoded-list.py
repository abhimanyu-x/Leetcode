class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        k=[]
        i=1
        while i<len(nums):
            k.append([nums[i-1],nums[i]])
            i+=2

        out=[]
        for i in k:
            out.extend([i[1]]*i[0])

        return out