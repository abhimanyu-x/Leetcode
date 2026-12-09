class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        mindiff = float('inf')
        arr.sort()
        k=[]

        for i in range(len(arr)-1):
            diff=arr[i+1]-arr[i]
            if diff<mindiff:
                mindiff=diff
                k=[[arr[i],arr[i+1]]]
            elif diff==mindiff:
                k.append([arr[i],arr[i+1]])

        return k