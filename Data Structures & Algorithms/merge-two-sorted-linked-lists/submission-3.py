# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
                # temp = l1
                # l1 = l1.next
                # temp.next = None
                # curr.next = temp
                # curr = curr.next
            else:
                curr.next = l2
                l2 = l2.next
                # temp = l2
                # l2 = l2.next
                # temp.next = None
                # curr.next = temp
                # curr = curr.next
            curr = curr.next
            # if l1.val <= l2.val:
            #     print(l1.val)
            #     curr.next = ListNode(l1.val)
            #     curr = curr.next
            #     l1 = l1.next
            # else:
            #     print(l2.val)
            #     curr.next = ListNode(l2.val)
            #     curr = curr.next
            #     l2 = l2.next    
        if l1:
            curr.next = l1
        if l2:
            curr.next = l2
        return dummy.next