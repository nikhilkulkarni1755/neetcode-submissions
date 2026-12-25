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
        second = prev
        first = head
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
        
        # dummy = ListNode()
        # res = dummy
        # while first and second:
        #     dummy.next = first
        #     dummy = dummy.next
        #     first = first.next
        #     dummy.next = second
        #     dummy = dummy.next
        #     second = second.next
        # if first:
        #     dummy.next = first
        
        # head = res.next
            