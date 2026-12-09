# Last updated: 12/9/2026, 10:52:10 AM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        dummy = node = ListNode()

        while head.next:
            if head.val == head.next.val:
                pass
            else:
                node.next = head
                node = node.next
            head = head.next

        node.next = head

        return dummy.next
            