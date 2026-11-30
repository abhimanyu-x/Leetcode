class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        c=0
        for i in range(len(numbers)):
            reqd=target-numbers[c]
            if reqd in numbers[c+1:]:
                return [c+1,numbers.index(reqd,c+1)+1]
            c+=1
