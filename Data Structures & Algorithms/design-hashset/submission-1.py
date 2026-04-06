class MyHashSet:

    def __init__(self):
        self.n = 10000 
        self.stala_lista = [None] * self.n

    def add(self, key: int) -> None:
        if self.contains(key):
            return
            
        for i in range(self.n):
            j = (key + i) % self.n
            if self.stala_lista[j] == None or self.stala_lista[j] == "USUNIĘTO":
                self.stala_lista[j] = key
                return

    def remove(self, key: int) -> None:
        for i in range(self.n):
            j = (key + i) % self.n
            if self.stala_lista[j] == key:
                self.stala_lista[j] = "USUNIĘTO"
                return
            elif self.stala_lista[j] == None:
                return

    def contains(self, key: int) -> bool:
        for i in range(self.n):
            j = (key + i) % self.n
            if self.stala_lista[j] == key:
                return True
            elif self.stala_lista[j] == None:
                return False
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)