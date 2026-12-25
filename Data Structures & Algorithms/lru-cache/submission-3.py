class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev, self.next = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.values = {}
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next, self.right.prev = self.right, self.left

    def insert(self, node):
        prev, nextnode = self.right.prev, self.right
        prev.next = nextnode.prev = node
        node.next, node.prev = nextnode, prev

    def remove(self, node):
        prev, nextnode = node.prev, node.next
        prev.next, nextnode.prev = nextnode, prev

    def get(self, key: int) -> int:
        if key in self.values:
            self.remove(self.values[key])
            self.insert(self.values[key])
            return self.values[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.values:
            self.remove(self.values[key])
        self.values[key] = Node(key, value)
        self.insert(self.values[key])

        if len(self.values) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            # del self.values[lru.key]
            self.values.pop(lru.key)
