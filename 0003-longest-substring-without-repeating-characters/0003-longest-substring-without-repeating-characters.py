class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=r=0
        maxlen=0
        k=[]
        while r<len(s):
            while s[r] in s[l:r]:
                l+=1
            maxlen=max(maxlen,r-l+1)
            r+=1
        return maxlen