class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        x=[]
        for i in image:
            x.append(i[::-1])

        flip=[]
        for i in x:
            flip.append([1-j for j in i])

        return flip