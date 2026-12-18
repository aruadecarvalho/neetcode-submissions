# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        s_half = slow.next
        slow.next = None
        prev = None
        while s_half:
            tmp = s_half.next
            s_half.next = prev
            prev = s_half
            s_half = tmp

        first, second = head, prev
        while second:
            first_nxt, s_nxt = first.next, second.next
            first.next = second
            second.next = first_nxt
            first = first_nxt
            second = s_nxt