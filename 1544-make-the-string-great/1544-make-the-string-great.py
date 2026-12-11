class Solution:
    def makeGood(self, s: str) -> str:
        k=[]
        for i in s:
            if k and k[-1].lower()==i.lower() and k[-1]!=i:
                k.pop()
            else:
                k.append(i)
        
        return "".join(k)
                