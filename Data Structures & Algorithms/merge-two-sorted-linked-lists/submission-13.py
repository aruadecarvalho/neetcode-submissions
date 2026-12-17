# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        worker = ListNode()
        anchor = worker

        while list1 and list2:
            if list1.val < list2.val:
                worker.next = list1
                list1 = list1.next
            else:
                worker.next = list2
                list2 = list2.next
            
            worker = worker.next
        
        worker.next = list1 or list2

        return anchor.next