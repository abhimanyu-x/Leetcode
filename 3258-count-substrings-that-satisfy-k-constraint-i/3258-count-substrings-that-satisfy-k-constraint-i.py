class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        l=0
        r=1
        c=0
        while r<=len(s):
            while s[l:r].count("0")>k and s[l:r].count("1")>k:
                l+=1
            c+=r-l
            r+=1
        
        return c