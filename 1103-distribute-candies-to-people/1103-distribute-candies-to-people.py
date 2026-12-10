class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        k=[0]*num_people
        c=0
        x=1
        while candies!=0:
            if candies<x:
                k[c]+=candies
                break
            else:
                k[c]+=x
            c+=1
            if c==num_people:
                c=0
            candies-=x
            x+=1

        return k