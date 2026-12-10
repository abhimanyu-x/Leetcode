class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={}
        for i in range(len(nums)):
            mp[nums[i]]=i

        for i in operations:
            nums[mp[i[0]]]=i[1]
            k=mp[i[0]]
            del mp[i[0]]
            mp[i[1]]=k

        return nums