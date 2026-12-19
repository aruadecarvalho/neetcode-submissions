# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1.  2.  3.  4. end
        # lr
        #.        l.     r
        dummy = ListNode(0, head)
        left, right = head, head
        for _ in range(n):
            right = right.next
        
        prev = dummy
        while right:
            prev = left
            left = left.next
            right = right.next
        
        prev.next = left.next
        left.next = None

        return dummy.next