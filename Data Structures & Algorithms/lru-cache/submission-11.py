class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        # self.prev, self.next = None, None
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        # self.capacity = 0
        self.capacity = capacity
        self.nodes = {}
        self.left, self.right = Node(0,0), Node(0,0)
        # forgot to add this
        self.left.next, self.right.prev = self.right, self.left

    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        # forgot to add second node at the end
        # prev.next, nxt.prev = node, node
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev

    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def get(self, key: int) -> int:
        # if in cache
        if key in self.nodes:
            # remove, then add
            # return value
            self.remove(self.nodes[key])
            self.insert(self.nodes[key])
            return self.nodes[key].value
        # else return -1
        return -1
        
    def put(self, key: int, value: int) -> None:
        # if in cache
        if key in self.nodes:
            # update the value in the cache
            # remove, then add node
            self.remove(self.nodes[key])
        self.nodes[key] = Node(key, value)
        self.insert(self.nodes[key])


        # else
            # add node to cache, then insert

        # if capacity > 
        if len(self.nodes) > self.capacity:
            # lru = self.right.next
            # remove(lru)
            # remove lru from cache, del self.cache[lru.key]
            lru = self.left.next
            self.remove(lru)
            del self.nodes[lru.key]