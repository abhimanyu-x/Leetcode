class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected=sorted(heights)
        c=0
        for i in range(len(heights)):
            if heights[i]!=expected[i]:
                c+=1
        
        return c