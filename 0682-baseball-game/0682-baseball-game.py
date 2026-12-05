class Solution:
    def calPoints(self, operations: list[str]) -> int:
        o=operations.copy()
        k=[]
        for i in range(len(o)):
            if o[i]=='+':
                k.append(k[-1]+k[-2])
            elif o[i]=='D':
                k.append(k[-1]*2)
            elif o[i]=='C':
                k.pop()
            else:
                k.append(int(o[i]))

        return sum(k)
