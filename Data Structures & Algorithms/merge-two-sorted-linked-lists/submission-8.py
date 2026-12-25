# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, s: Optional[ListNode], t: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        while s and t:
            if s.val < t.val:
                curr.next = s
                s = s.next
            else:
                curr.next = t
                t = t.next
            curr = curr.next
        
        if s:
            curr.next = s
        if t:
            curr.next = t
        
        return  dummy.next