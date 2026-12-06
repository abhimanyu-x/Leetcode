# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pre(self,root,a):
        if root is None:
            return 
        self.pre(root.left,a)
        a.append(root.val)
        self.pre(root.right,a)
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        a=[]
        self.pre(root,a)
        k=float('inf')
        for i in range(1,len(a)):
            k=min(k,a[i]-a[i-1])
        return k