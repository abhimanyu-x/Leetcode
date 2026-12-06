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
        a.append(root.val)
        self.pre(root.left,a)
        self.pre(root.right,a)
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        a=[]
        self.pre(root,a)
        a=list(set(a))
        a.remove(min(a))
        if len(a)>=1:
            return min(a)
        else:
            return -1
