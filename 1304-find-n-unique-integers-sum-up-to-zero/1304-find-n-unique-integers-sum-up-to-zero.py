class Solution:
    def sumZero(self, n: int) -> list[int]:
        k=[]
        if n%2==0:
            for i in range(-(n//2),(n//2)+1):
                if i!=0:
                    k.append(i)
        else:
            for i in range(-(n//2),(n//2)+1):
                k.append(i)
        
        return k