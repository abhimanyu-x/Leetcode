class Solution:
    def hammingWeight(self, n: int) -> int:
        k=int(bin(n)[2:])
        c=0
        while k!=0:
            d=k%10
            if d==1:
                c+=1
            k=k//10

        return c