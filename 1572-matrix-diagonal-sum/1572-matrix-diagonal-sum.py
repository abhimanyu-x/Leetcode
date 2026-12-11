class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        s=0
        for i in range(len(mat)):
            s+=mat[i][i]+mat[i][len(mat)-1-i]

        if len(mat)%2==0:
            return s
        else:
            x=len(mat)//2
            return s-mat[x][x]