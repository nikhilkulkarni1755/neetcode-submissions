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
        
        prev, curr = None, slow.next
        slow.next = None

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        first, second = head, prev

        dummy = ListNode(0)
        while second:
            dummy.next = first
            first = first.next
            dummy = dummy.next
            dummy.next = second
            second = second.next
            dummy = dummy.next
        
        if first:
            dummy.next = first
        
        head = dummy.next