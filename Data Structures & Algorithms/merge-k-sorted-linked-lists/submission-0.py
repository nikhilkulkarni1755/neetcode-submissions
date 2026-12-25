# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        
        while len(lists) > 1:
            one = lists.pop(0)
            two = lists.pop(0)
            lists.append(self.mergeLists(one, two))
        return lists[0]

    def mergeLists(self, s, t):
        dummy = ListNode()
        curr = dummy

        while s and t:
            if s.val <= t.val:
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
        return dummy.next