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
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        a=[]
        self.pre(root,a)
        k=a[0]
        for i in range(1,len(a)):
            if a[i]!=k:
                return False

        return True