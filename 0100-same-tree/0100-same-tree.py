# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pre(self,root,a):
        if root is None:
            a.append(None)
            return
        a.append(root.val)
        self.pre(root.left,a)
        self.pre(root.right,a)
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        a=[]
        b=[]
        self.pre(p,a)
        self.pre(q,b)
        if a==b and len(a)==len(b):
            return True
        else:
            return False