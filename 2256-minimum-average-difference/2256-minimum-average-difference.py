class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        mindiff=float('inf')
        total=sum(nums)
        ans=0
        left=0
        right=0
        n=len(nums)
        for i in range(len(nums)):
            left+=nums[i]
            right=total-left
            l=left//(i+1)
            r=right//(n-i-1) if i!=n-1 else 0
            k=abs(l-r)
            if k<mindiff:
                mindiff=k
                ans=i

        return ans