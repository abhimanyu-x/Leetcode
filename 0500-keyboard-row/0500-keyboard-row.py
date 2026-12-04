class Solution:
    def findWords(self,words:list[str])->list[str]:
        r1="qwertyuiop"
        r2="asdfghjkl"
        r3="zxcvbnm"
        k=[]
        for i in words:
            s=i.lower()
            if all(j in r1 for j in s) or all(j in r2 for j in s) or all(j in r3 for j in s):
                k.append(i)
        return k