class Solution:
    def reverse(self, x: int) -> int:
        if x>0:
            k=0
            limit=pow(2,31)-1
            while x!=0:
                d=x%10
                if k>limit//10 or (k==limit//10 and d>limit%10):
                    return 0
                else:
                    k=k*10+d
                x=x//10
            return k
        else:
            k=0
            limit=pow(2,31)
            t=abs(x)
            while t!=0:
                d=t%10
                if k>limit//10 or (k==limit//10 and d>limit%10):
                    return 0
                else:
                    k=k*10+d
                t=t//10
            return -k
        