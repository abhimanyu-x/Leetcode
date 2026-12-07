class Solution:
    def minimumBuckets(self,hamsters:str)->int:
        s=list(hamsters)
        c=0
        for i in range(len(s)):
            if s[i]=="H":
                if i>0 and s[i-1]=="B":
                    continue
                elif i+1<len(s) and s[i+1]==".":
                    s[i+1]="B"
                    c+=1
                elif i>0 and s[i-1]==".":
                    s[i-1]="B"
                    c+=1
                else:
                    return -1
        return c