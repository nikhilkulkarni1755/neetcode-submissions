# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # use slow and fast to divide the ll
        # then 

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

        dummy = ListNode()
        curr = dummy

        while second:
            curr.next = first
            first = first.next
            curr = curr.next
            curr.next = second
            second = second.next
            curr = curr.next

        if first:
            curr.next = first

        head = dummy.next

        # return head