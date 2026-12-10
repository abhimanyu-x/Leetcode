class Solution:
    def sortByBits(self, arr: list[int]) -> list[int]:
        k=[]
        for i in arr:
            k.append((bin(i).count('1'),i))

        k.sort()
        return [i[1] for i in k]