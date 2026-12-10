from math import factorial
class Solution:
    def prime(self,n):
        if n==1:
            return False
        if n==2:
            return True
        for i in range(2,n):
            if n%i==0:
                return False
        return True
    def numPrimeArrangements(self, n: int) -> int:
        p=0
        for i in range(1,n+1):
            if self.prime(i):
                p+=1
        
        return (factorial(p)*factorial(n-p))%(pow(10,9)+7)