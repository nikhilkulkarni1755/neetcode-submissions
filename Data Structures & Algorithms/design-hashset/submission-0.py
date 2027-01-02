class MyHashSet:

    # hashset
    # so we need to look for unique values
    # would a stack be needed
    # we have to make sure list could work
    # 

    def __init__(self):
        self.vals = defaultdict(list)
        # self.size = 0          

    def add(self, key: int) -> None:
        if self.contains(key):
            return None
        else:
            self.vals[key] = 1
            # self.size += 1
            return None

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.vals[key] = 0
        return None

    def contains(self, key: int) -> bool:
        if self.vals[key] == 1:
            return True
        else:
            return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)