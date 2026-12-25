# Last updated: 12/25/2026, 2:52:52 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def flatten(self, root: TreeNode | None) -> None:
9        """
10        Do not return anything, modify root in-place instead.
11        """
12        # flatten the root tree and return the list tail
13        def dfs(root):
14            if not root:
15                return None
16            
17            leftTail = dfs(root.left)
18            rightTail = dfs(root.right)
19
20            if leftTail:
21                leftTail.right = root.right
22                root.right = root.left
23                root.left = None
24            
25            last = rightTail or leftTail or root
26            return last
27        
28        dfs(root)