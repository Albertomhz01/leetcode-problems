# Last updated: 12/22/2026, 10:15:35 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7from collections import deque
8class Solution:
9    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
10        if not root:
11            return
12        
13        def DFS(node):
14            if not node:
15                return
16            node.left, node.right = node.right, node.left
17            DFS(node.left)
18            DFS(node.right)
19        
20        DFS(root)
21        return root