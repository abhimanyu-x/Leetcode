class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        x=code+code
        out=[]
        if k>0:
            l=0
            r=k
            for i in range(len(code)):
                out.append(sum(x[l+1:r+1]))
                l+=1
                r+=1
            return out
        elif k<0:
            l=len(code)
            r=len(code)+k
            for i in range(len(code)):
                out.append(sum(x[l-1:r-1:-1]))
                l+=1
                r+=1
            return out
        else:
            return [0]*len(code)