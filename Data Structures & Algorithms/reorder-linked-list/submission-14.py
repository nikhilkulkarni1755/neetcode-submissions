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
        
        curr = slow.next
        prev = None
        slow.next = None

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        first, second = head, prev
        dummy = ListNode()
        curr = dummy

        while second:
            tmp1, tmp2 = first, second
            first, second = first.next, second.next
            curr.next = tmp1
            curr = curr.next
            curr.next = tmp2
            curr = curr.next
        if first:
            curr.next = first
        # return dummy.next
        head = dummy.next