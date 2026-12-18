class MyHashMap:

    def __init__(self):
        self.data = []
        

    def put(self, key: int, value: int) -> None:
        new_pair = [key, value]
        for pair in self.data:
            if key == pair[0]:
                self.data.remove(pair)
        
        self.data.append(new_pair)
        
        

    def get(self, key: int) -> int:
        for pair in self.data:
            if key == pair[0]:
                return pair[1]
            
        return -1
        

    def remove(self, key: int) -> None:
        for pair in self.data:
            if key == pair[0]:
                self.data.remove(pair)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)