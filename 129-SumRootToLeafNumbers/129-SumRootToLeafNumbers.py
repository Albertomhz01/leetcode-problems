# Last updated: 12/9/2026, 10:52:05 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return

        memo = list()
        res = list()

        def dfs(node):
            if node is None:
                return
            
            nonlocal memo
            memo.append(node.val)
            if node.left is None and node.right is None:
                res.append("".join(map(str, memo)))
            dfs(node.left)
            dfs(node.right)
            memo.pop()

        dfs(root)
        for ii in range(len(res)):
            res[ii] = int(res[ii])

        return sum(res)