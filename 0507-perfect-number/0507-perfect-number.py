class Solution:
    def checkPerfectNumber(self,num:int)->bool:
        a=[]
        if num==1:
            return False
        for i in range(1,int(num**0.5)+1):
            if num%i==0:
                a.append(i)
                if i!=1 and i!=num//i:
                    a.append(num//i)
        return sum(a)==num