

class LRUCache:
    def __init__(self, capacity: int):
        self.my_dict = {}
        self.capacity = capacity
        self.data_query = []

    def get(self, key):
        if key in self.data_query:
            self.data_query.remove(key)
            self.data_query.append(key)
        else:
            return None

        return self.my_dict[key]

    def put(self, key, value):
        if key not in self.data_query:
            if self.capacity - len(self.data_query) <= 0:
                del self.my_dict[self.data_query[0]]
                del self.data_query[0]
            self.data_query.append(key)
        else:
            self.data_query.remove(key)
            self.data_query.append(key)

        self.my_dict[key] = value

    def check_dict(self):
        return self.my_dict, self.data_query


cache = LRUCache(capacity=3)
cache.put("a", 1)
cache.put("a", 1)
cache.put("b", 2)
print(cache.check_dict())
cache.put("c", 3)
print(cache.check_dict())

cache.get("a")  # 1
print(cache.check_dict())

cache.get("b")  # 1
print(cache.check_dict())

cache.get("x")  # 1
print(cache.check_dict())

cache.put("d", 4)
print(cache.check_dict())

cache.get("a")  # 1

print(cache.check_dict())

