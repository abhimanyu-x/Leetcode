class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones.sort(reverse=True)
        k=stones.copy()
        while len(k)>1:
            k.sort(reverse=True)
            if k[0]==k[1]:
                k.pop(1)
                k.pop(0)
            else:
                k[0]=k[0]-k[1]
                k.pop(1)

        return k[0] if k else 0