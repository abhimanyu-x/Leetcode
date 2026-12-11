class Solution:
    def kLengthApart(self,nums:list[int],k:int)->bool:
        a=map(str,nums)
        s="".join(a)
        x=s.split("1")[1:-1]
        for i in x:
            if len(i)<k:
                return False

        return True