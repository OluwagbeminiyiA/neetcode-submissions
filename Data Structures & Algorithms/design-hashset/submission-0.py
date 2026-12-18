class MyHashSet:

    def __init__(self):
        self.buckets = [[] for _ in range(1009)]
        

    def add(self, key: int) -> None:
        idx = key % 1009
        if key not in self.buckets[idx]:
            self.buckets[idx].append(key)
        

    def remove(self, key: int) -> None:
        idx = key % 1009
        if key in self.buckets[idx]:
            self.buckets[idx].remove(key)
        

    def contains(self, key: int) -> bool:
        idx = key % 1009
        return key in self.buckets[idx]
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)