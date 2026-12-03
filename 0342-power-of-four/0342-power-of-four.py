class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n==1:
            return True
        low=1
        high=n.bit_length()
        while low<=high:
            mid=(high+low)//2
            if pow(4,mid)==n:
                return True
            elif pow(4,mid)<n:
                low=mid+1
            else:
                high=mid-1
        
        return False