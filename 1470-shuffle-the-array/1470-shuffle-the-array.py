class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        a=nums[:len(nums)//2]
        b=nums[len(nums)//2::]
        out=[]
        for i in range(len(nums)//2):
            out.append(a[i])
            out.append(b[i])
        
        return out