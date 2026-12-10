class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        for i in matrix:
            c=0
            x=min(i)
            pos=i.index(x)
            for j in range(len(matrix)):
                if x>=matrix[j][pos]:
                    c+=1
            if c==len(matrix):
                return [x]
        return []
