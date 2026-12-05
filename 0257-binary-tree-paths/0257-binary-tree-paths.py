# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pre(self,root,a,s):
        if root is None:
            return 
        s+=str(root.val)
        if root.left is None and root.right is None:
            a.append(s)
            return 
        s+="->"
        self.pre(root.left,a,s)
        self.pre(root.right,a,s)
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        a=[]
        s=""
        self.pre(root,a,s)
        return a