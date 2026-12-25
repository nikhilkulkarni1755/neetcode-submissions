"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}
        nodes[None] = None

        curr = head

        while curr:
            nodes[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        # res = ListNode()

        while curr:
            node = nodes[curr]
            node.next = nodes[curr.next]
            node.random = nodes[curr.random]
            curr = curr.next

        return nodes[head]