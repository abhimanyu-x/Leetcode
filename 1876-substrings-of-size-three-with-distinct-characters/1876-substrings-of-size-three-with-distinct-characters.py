class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        l=0
        r=3
        k=[]
        while r<=len(s):
            if len(s[l:r])==len(set(s[l:r])):
                k.append(s[l:r])
            l+=1
            r+=1

        return len(k)