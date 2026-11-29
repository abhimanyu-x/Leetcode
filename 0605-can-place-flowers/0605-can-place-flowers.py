class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n==0:
            return True
        if len(flowerbed)==1:
            if flowerbed[0]==0 and n==1:
                return True
            elif flowerbed[0]==0 and n>1:
                return False
            if flowerbed[0]==1:
                return False
        k=flowerbed.copy()
        c=0
        for i in range(len(flowerbed)):
            if i==0:
                if k[0]==0 and k[1]==0:
                    k[0]=1
                    c+=1
            elif i==len(k)-1:
                if k[i]==0 and k[i-1]==0:
                    k[i]=1
                    c+=1
            else:
                if k[i-1]==0 and k[i+1]==0 and k[i]==0:
                    k[i]=1
                    c+=1

        if c>=n:
            return True
        else:
            return False