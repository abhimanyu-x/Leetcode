class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n=sorted(nums)
        t=0
        for i in range(1,len(n)+1):
            if i not in n:
                t=i
                break
        for i in range(1,len(n)):
            if n[i]==n[i-1]:
                return [n[i],t]