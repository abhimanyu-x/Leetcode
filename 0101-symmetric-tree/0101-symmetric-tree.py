# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def left(self,root,a):
        if root is None:
            a.append(None)
            return 
        a.append(root.val)
        self.left(root.left,a)
        self.left(root.right,a)
    def right(self,root,b):
        if root is None:
            b.append(None)
            return 
        b.append(root.val)
        self.right(root.right,b)
        self.right(root.left,b)
    def isSymmetric(self, root: TreeNode | None) -> bool:
        a=[]
        b=[]
        self.left(root.left,a)
        self.right(root.right,b)
        if a==b:
            return True
        else:
            return False