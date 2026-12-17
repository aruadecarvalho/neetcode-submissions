# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        
        anchor = ListNode(0, head)
        curr = anchor
        idx_to_remove = length - n
        for _ in range(idx_to_remove):
            curr = curr.next
        
        curr.next = curr.next.next

        return anchor.next
            