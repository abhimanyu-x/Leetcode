class Solution:
    def div(self,n):
        x=len(str(n))
        a=n
        c=0
        while n!=0:
            d=n%10
            if d==0:
                return False
            if a%d==0:
                c+=1
            n=n//10
        if c==x:
            return True
        else:
            return False
    def selfDividingNumbers(self,left:int,right:int)->list[int]:
        k=[]
        for i in range(left,right+1):
            if self.div(i):
                k.append(i)
        return k