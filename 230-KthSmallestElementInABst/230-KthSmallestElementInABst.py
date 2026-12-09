# Last updated: 12/9/2026, 10:51:59 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if root is None:
            return

        memo = []

        def dfs(node):
            if not node: return

            memo.append(node.val)
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        memo = sorted(memo)
        return memo[k-1]