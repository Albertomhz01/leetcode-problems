# Last updated: 12/9/2026, 12:20:42 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, x):
4#         self.val = x
5#         self.next = None
6
7class Solution:
8    def hasCycle(self, head: Optional[ListNode]) -> bool:
9        if head is None or head.next is None:
10            return False
11        
12        fast_node = head.next
13        slow_node = head
14
15        while slow_node:
16            try:
17                fast_node = fast_node.next.next
18                slow_node = slow_node.next
19            except:
20                return False
21            if fast_node == slow_node:
22                return True