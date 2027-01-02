class MyHashMap:

    def __init__(self):
        self.vals = defaultdict(lambda: None)
        # self.size

    def put(self, key: int, value: int) -> None:
        self.vals[key] = value

    def get(self, key: int) -> int:
        # return self.vals[key] if self.vals[key] != 0 else return -1
        return self.vals[key] if self.vals[key] != None else -1

    def remove(self, key: int) -> None:
        self.vals[key] = None
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)