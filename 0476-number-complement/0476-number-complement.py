class Solution:
    def findComplement(self, num: int) -> int:
        k=bin(num)[2::]
        s=""
        for i in k:
            if i=="0":
                s+="1"
            else:
                s+="0"
        
        return int(s,2)