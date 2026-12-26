
class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.head = None
        self.tail = None
        self.capacity = capacity

    def unlink(self, key):
        prev, _, nxt = self.cache[key]

        if prev is not None:
            self.cache[prev][2] = nxt
        else:
            self.head = nxt

        if nxt is not None:
            self.cache[nxt][0] = prev
        else:
            self.tail = prev

    def append(self, key):
        self.cache[key][0] = self.tail
        self.cache[key][2] = None

        if self.tail is not None:
            self.cache[self.tail][2] = key
        else:
            self.head = key

        self.tail = key

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        self.unlink(key)
        self.append(key)

        return self.cache[key][1]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.unlink(key)

        self.cache[key] = [None, value, None]
        self.append(key)

        if len(self.cache) > self.capacity:
            lru = self.head
            self.unlink(lru)
            del self.cache[lru]
