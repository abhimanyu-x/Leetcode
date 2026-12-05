from fractions import Fraction
class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
        c=coordinates
        if c[1][0]==c[0][0]:
            for i in c:
                if i[0]!=c[0][0]:
                    return False
            return True
        m=Fraction((c[1][1]-c[0][1]),(c[1][0]-c[0][0]))
        b=c[0][1]-m*c[0][0]
        for i in c:
            if i[1]!=m*i[0]+b:
                return False
        
        return True