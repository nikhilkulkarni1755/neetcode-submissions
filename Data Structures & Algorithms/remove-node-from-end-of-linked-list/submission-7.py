# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = head

        while curr and n > 0:
            curr = curr.next
            n -= 1
        
        # curr currently shows the difference
        # curr is needed, ptr = dummy
        
        ptr = dummy

        while curr:
            ptr = ptr.next
            curr = curr.next
        ptr.next = ptr.next.next

        return dummy.next