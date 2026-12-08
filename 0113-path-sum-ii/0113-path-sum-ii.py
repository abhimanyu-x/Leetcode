# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,root,path,a):
        if root is None:
            return
        path.append(root.val)
        if root.left is None and root.right is None:
            a.append(path.copy())
        else:
            self.dfs(root.left,path,a)
            self.dfs(root.right,path,a)

        path.pop()

    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        a=[]
        self.dfs(root,[],a)
        k=[]
        for i in a:
            if sum(i)==targetSum:
                k.append(i)

        return k