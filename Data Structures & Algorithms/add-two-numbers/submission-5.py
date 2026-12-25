# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l: Optional[ListNode], t: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        carryover = 0

        while l or t or carryover:
            v1 = l.val if l else 0
            v2 = t.val if t else 0
            total = v1 + v2 + carryover

            carryover = total // 10

            curr.next = ListNode(total % 10)
            curr = curr.next

            l = l.next if l else None
            t = t.next if t else None
        return dummy.next